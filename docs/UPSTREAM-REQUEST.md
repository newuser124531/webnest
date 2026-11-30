# Draft message to the community Gecko maintainer

Hi,

I'm developing WebNest, an MIT-licensed native Sailfish web app generator using
your ESR153 embedding, tested on the Jolla Phone (2026) with Sailfish OS 5.2.
I'd like to distribute WebNest on OpenRepos without asking users to install a
second browser application or replace their stock browser.

WebNest explicitly depends on xulrunner-qt5-next153, qtmozembed-qt5-next153,
embedlite-components-qt5-next153 and the three
sailfish-components-webview-qt5-next153 packages (main, pickers and popups).
I would prefer to reuse your existing repository and update stream.

The newest ARM64 xulrunner RPM I could locate is 153.2.0-12; Mozilla released
ESR 153.8.0 on 24 November 2026. Is a newer compatible RPM set available, or
are the intervening security fixes backported? Is there a maintained update
path you recommend? Would you be comfortable with WebNest depending on your
packages through OpenRepos, and do you know whether cross-repository dependency
selection is currently supported? If that is unavailable, I'd like to discuss
an approved way to distribute the dependencies without maintaining a duplicate
unpatched engine.

Thank you for your work on the Sailfish port.
