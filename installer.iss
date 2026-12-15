[Setup]
AppName=Cashmere Money Lending
AppVersion=1.0
AppPublisher=Savvy-soft Technologies
AppPublisherURL=tel:+256770960837
DefaultDirName={autopf}\SavvySoft\Cashmere
DefaultGroupName=Cashmere Money Lending
OutputDir=Output
OutputBaseFilename=Cashmere_Setup
SetupIconFile=cashmere.ico
UninstallDisplayIcon={app}\Cashmere.exe
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "dist\Cashmere.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Cashmere Money Lending"; Filename: "{app}\Cashmere.exe"
Name: "{group}\Uninstall Cashmere"; Filename: "{uninstallexe}"
Name: "{autodesktop}\Cashmere Money Lending"; Filename: "{app}\Cashmere.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\Cashmere.exe"; Description: "{cm:LaunchProgram,Cashmere Money Lending}"; Flags: nowait postinstall skipifsilent
