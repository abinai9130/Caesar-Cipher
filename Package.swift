// swift-tools-version: 5.9
import PackageDescription

let package = Package(
    name: "CaesarCipher",
    products: [
        .library(name: "CaesarCipher", targets: ["CaesarCipher"]),
    ],
    targets: [
        .target(name: "CaesarCipher"),
        .testTarget(
            name: "CaesarCipherTests",
            dependencies: ["CaesarCipher"]
        ),
    ]
)
