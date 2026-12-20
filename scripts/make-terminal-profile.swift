// Makes terminals/Glintline.terminal (macOS Terminal.app profile) from palette.json.
// Run from the repo root: swift scripts/make-terminal-profile.swift
import AppKit

let root = URL(fileURLWithPath: #filePath).deletingLastPathComponent().deletingLastPathComponent()
let p = try! JSONSerialization.jsonObject(with: Data(contentsOf: root.appending(path: "palette.json"))) as! [String: Any]

func color(_ key: String) -> Data { archive(p[key] as! String) }
func archive(_ hex: String) -> Data {
    let v = Int(hex.dropFirst(), radix: 16)!
    let c = NSColor(srgbRed: CGFloat(v >> 16 & 255) / 255, green: CGFloat(v >> 8 & 255) / 255,
                    blue: CGFloat(v & 255) / 255, alpha: 1)
    return try! NSKeyedArchiver.archivedData(withRootObject: c, requiringSecureCoding: false)
}

let names = ["Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White"]
let ansi = p["ansi"] as! [String]
let font = NSFont.monospacedSystemFont(ofSize: 13, weight: .regular)   // SF Mono
var profile: [String: Any] = [
    "name": "Glintline", "type": "Window Settings", "ProfileCurrentVersion": 2.07,
    "BackgroundColor": color("background"), "TextColor": color("foreground"),
    "TextBoldColor": color("bold"), "CursorColor": color("cursor"),
    "SelectionColor": color("selection_background"),
    "Font": try! NSKeyedArchiver.archivedData(withRootObject: font, requiringSecureCoding: false),
    "FontAntialias": true, "UseBrightBold": false, "CursorType": 1, "CursorBlink": true,
    "columnCount": 110, "rowCount": 32, "ShowWindowSettingsNameInTitle": false,
]
for (i, n) in names.enumerated() {
    profile["ANSI\(n)Color"] = archive(ansi[i])
    profile["ANSIBright\(n)Color"] = archive(ansi[i + 8])
}
let out = root.appending(path: "terminals/Glintline.terminal")
try! PropertyListSerialization.data(fromPropertyList: profile, format: .xml, options: 0).write(to: out)
print("wrote terminals/Glintline.terminal")
