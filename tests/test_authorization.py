"""Exercise the actual registrar authorization functions with a fake system bus.

This is deliberately a unit test, not a test of Sailfish's authentication agent.
The AST extraction avoids importing the installed root-only service and dbus/GLib
bindings on non-Sailfish hosts.
"""
import ast
import hmac
from pathlib import Path
import time
from types import SimpleNamespace
import unittest
from unittest.mock import Mock
import uuid


class BusError(Exception):
    def get_dbus_name(self):
        return 'org.freedesktop.DBus.Error.NoReply'

    def get_dbus_message(self):
        return 'Timed out waiting for authorization'


class Denied(Exception):
    pass


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        source = Path(__file__).resolve().parents[1] / 'registrar/registrar.py'
        parsed = ast.parse(source.read_text())
        methods = next(node for node in parsed.body if isinstance(node, ast.ClassDef) and node.name == 'Registrar')
        subset = [node for node in parsed.body if isinstance(node, ast.Assign) and all(isinstance(t, ast.Name) and t.id in {'NAME','PATH','ACTION','BUS_NAME','BUS_PATH','POLKIT_NAME','POLKIT_PATH','POLKIT_INTERFACE','AUTH_TIMEOUT'} for t in node.targets)]
        subset += [node for node in parsed.body if isinstance(node, ast.FunctionDef) and node.name == 'error_name']
        subset += [node for node in methods.body if isinstance(node, ast.FunctionDef) and node.name in {'authorize','perform'}]
        self.bus = Mock()
        self.log = Mock()
        self.dbus = SimpleNamespace(SystemBus=Mock(return_value=self.bus), DBusException=BusError, String=lambda value, **kwargs: value, UInt32=int)
        self.registry = Mock()
        ns = dict(hmac=hmac, time=time, uuid=uuid, dbus=self.dbus, log_stage=self.log, Denied=Denied, w=self.registry)
        exec(compile(ast.Module(body=subset, type_ignores=[]),str(source),'exec'),ns)
        self.service=SimpleNamespace(owner=100000,key='a'*64,last=0)
        self.service.authorize=lambda sender,key: ns['authorize'](self.service,sender,key)
        self.perform=lambda sender,key,operation: ns['perform'](self.service,sender,key,operation)

    def test_explicit_signature_and_recheck(self):
        self.bus.call_blocking.side_effect=[100000,(True,False,{}),100000]
        self.service.authorize(':1.20','a'*64)
        self.dbus.SystemBus.assert_called_once_with(private=True)
        calls=self.bus.call_blocking.call_args_list
        self.assertEqual([c.args[3] for c in calls],['GetConnectionUnixUser','CheckAuthorization','GetConnectionUnixUser'])
        self.assertEqual(calls[1].args[4],'(sa{sv})sa{ss}us')
        args=calls[1].args[5]
        self.assertEqual(args[:4],(('system-bus-name',{'name':':1.20'}),'org.webnest.manage-webapps',{},0))
        self.assertTrue(args[4])
        self.assertEqual(calls[1].kwargs['timeout'],10)
        self.bus.close.assert_called_once()

    def test_no_mutation_on_denial_or_challenge(self):
        self.bus.call_blocking.side_effect=[100000,(False,True,{})]
        operation=Mock()
        with self.assertRaisesRegex(Denied,'not approved'):
            self.perform(':1.20','a'*64,operation)
        operation.assert_not_called(); self.registry.Registry.assert_not_called()

    def test_explicit_denial_never_mutates(self):
        self.bus.call_blocking.side_effect=[100000,(False,False,{})]
        operation=Mock()
        with self.assertRaisesRegex(Denied,'not approved'):
            self.perform(':1.20','a'*64,operation)
        operation.assert_not_called(); self.registry.Registry.assert_not_called()

    def test_timeout_is_reported_and_cancellation_requested(self):
        self.bus.call_blocking.side_effect=[100000,BusError(),None]
        with self.assertRaisesRegex(Denied,'polkit-check.*NoReply.*Timed out'):
            self.service.authorize(':1.20','a'*64)
        calls=self.bus.call_blocking.call_args_list
        self.assertEqual(calls[-1].args[3],'CancelCheckAuthorization')
        self.assertEqual(calls[-1].args[5],(calls[1].args[5][4],))
        self.bus.close.assert_called_once()

    def test_wrong_uid_rejected_before_authorization(self):
        self.bus.call_blocking.return_value=200000
        with self.assertRaisesRegex(Denied,'Only the device owner'):
            self.service.authorize(':1.20','a'*64)
        self.assertEqual(self.bus.call_blocking.call_count,1)

    def test_changed_caller_after_authorization_denied(self):
        self.bus.call_blocking.side_effect=[100000,(True,False,{}),200000]
        with self.assertRaisesRegex(Denied,'Caller disconnected or changed'):
            self.service.authorize(':1.20','a'*64)

    def test_invalid_capability_never_contacts_bus(self):
        with self.assertRaisesRegex(Denied,'access denied'):
            self.service.authorize(':1.20','b'*64)
        self.dbus.SystemBus.assert_not_called()
