#pragma once

#include <memory>

#include <rex/rex_app.h>

// Minimal ReXApp wrapper for the Halo 3 entrypoint. Halo-specific imports,
// DLL loading, fibers, audio hooks, and graphics hooks will be added as
// bring-up logs identify the required behavior.
class Halo3App final : public rex::ReXApp {
 public:
  using rex::ReXApp::ReXApp;

  static std::unique_ptr<rex::ui::WindowedApp> Create(
      rex::ui::WindowedAppContext& ctx) {
    return std::unique_ptr<Halo3App>(
        new Halo3App(ctx, "halo3", PPCImageConfig));
  }
};
