// 가이드 사진용 워터마크 (600 x 900, 투명 PNG) 만들기 — macOS
//   swift learn-src/builder/make_watermark.swift learn-src/builder/watermark.png
// build_guides.py 가 이 PNG 를 ffmpeg overlay 로 모든 가이드 사진에 새겨 넣는다.
import AppKit
import CoreText

let W: CGFloat = 600, H: CGFloat = 900
let out = CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : "watermark.png"
let cs = CGColorSpace(name: CGColorSpace.sRGB)!
let ctx = CGContext(data: nil, width: Int(W), height: Int(H), bitsPerComponent: 8, bytesPerRow: 0, space: cs,
                    bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
ctx.clear(CGRect(x: 0, y: 0, width: W, height: H))

func line(_ text: String, size: CGFloat, weight: NSFont.Weight, color: CGColor, kern: CGFloat = 0,
          stroke: CGColor? = nil, strokeWidth: CGFloat = 0) -> CTLine {
    let font = NSFont.systemFont(ofSize: size, weight: weight)
    var attrs: [NSAttributedString.Key: Any] = [.font: font, .foregroundColor: NSColor(cgColor: color)!, .kern: kern]
    if let stroke {
        // 음수 = 채우기 + 테두리. 밝은 배경(하늘·벽)에서도 보이게 어두운 테두리를 옅게 두른다
        attrs[.strokeColor] = NSColor(cgColor: stroke)!
        attrs[.strokeWidth] = -strokeWidth
    }
    return CTLineCreateWithAttributedString(NSAttributedString(string: text, attributes: attrs))
}

func width(_ l: CTLine) -> CGFloat { CGFloat(CTLineGetTypographicBounds(l, nil, nil, nil)) }

// 1) 가운데 대각선 큰 글자 — 모서리만 잘라내도 지워지지 않게, 사진을 해치지 않을 만큼 옅게
ctx.saveGState()
ctx.translateBy(x: W / 2, y: H / 2)
ctx.rotate(by: .pi / 6)
let big = line("ZUPLY", size: 120, weight: .heavy, color: CGColor(gray: 1, alpha: 0.20), kern: 14,
               stroke: CGColor(gray: 0, alpha: 0.13), strokeWidth: 1.6)
ctx.textPosition = CGPoint(x: -width(big) / 2, y: -40)
CTLineDraw(big, ctx)
ctx.restoreGState()

// 2) 오른쪽 아래 배지 — ZUPLY · zuply.co.kr
let brand = line("ZUPLY", size: 22, weight: .heavy, color: CGColor(gray: 1, alpha: 0.96), kern: 1.5)
let site = line("zuply.co.kr", size: 17, weight: .semibold, color: CGColor(gray: 1, alpha: 0.92))
let gap: CGFloat = 9, padX: CGFloat = 14, padY: CGFloat = 9
let bw = width(brand) + gap + width(site) + padX * 2, bh: CGFloat = 22 + padY * 2
let badge = CGRect(x: W - bw - 16, y: 16, width: bw, height: bh)
ctx.addPath(CGPath(roundedRect: badge, cornerWidth: bh / 2, cornerHeight: bh / 2, transform: nil))
ctx.setFillColor(CGColor(red: 0.04, green: 0.04, blue: 0.06, alpha: 0.55))
ctx.fillPath()
ctx.textPosition = CGPoint(x: badge.minX + padX, y: badge.minY + padY + 3)
CTLineDraw(brand, ctx)
ctx.textPosition = CGPoint(x: badge.minX + padX + width(brand) + gap, y: badge.minY + padY + 4)
CTLineDraw(site, ctx)

let rep = NSBitmapImageRep(cgImage: ctx.makeImage()!)
try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: out))
print("wrote", out)
