import StoreKit
import UIKit

func say(_ s: String) { print(s); fflush(stdout) }

class AppDelegate: UIResponder, UIApplicationDelegate {
  func application(_ a: UIApplication, didFinishLaunchingWithOptions o: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
    Task {
      say("STOREFRONT \(await Storefront.current?.countryCode ?? "none")")
      do {
        let ids = ["nimbus_plus_annual", "nimbus_plus_monthly", "nimbus_plus_lifetime"]
        let found = try await Product.products(for: ids)
        say("FOUND \(found.count)")
        for p in found {
          say("PRODUCT \(p.id) \(p.displayPrice)")
          if let s = p.subscription {
            say("  INTRO \(s.introductoryOffer.map { "\($0.paymentMode.rawValue) \($0.period.value) \($0.period.unit) x\($0.periodCount) price \($0.price)" } ?? "NONE")")
            say("  ELIGIBLE \(await s.isEligibleForIntroOffer)")
          }
          say("  RAW \(String(decoding: p.jsonRepresentation, as: UTF8.self))")
        }
      } catch { say("ERROR \(error)") }
      say("DONE"); exit(0)
    }
    return true
  }
}
UIApplicationMain(CommandLine.argc, CommandLine.unsafeArgv, nil, NSStringFromClass(AppDelegate.self))
