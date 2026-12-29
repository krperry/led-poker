; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{81E5689A-020C-5485-966C-026FC7DC3D9D}
AppName=LED Poker
AppVersion={#AppVersion}
AppVerName=LED Poker {#AppVersion}
DefaultDirName={autopf}\LED Poker
DefaultGroupName=LED Poker
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDPokerSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDPoker.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDPoker\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Poker"; Filename: "{app}\LEDPoker.exe"
Name: "{autodesktop}\LED Poker"; Filename: "{app}\LEDPoker.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDPoker.exe"; Description: "&Play LED Poker now"; Flags: nowait postinstall skipifsilent
