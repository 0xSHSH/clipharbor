
cmake_minimum_required(VERSION 3.16)
project(clipharbor VERSION 1.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()

find_package(PkgConfig REQUIRED)

pkg_check_modules(GTK3 REQUIRED gtk+-3.0)
pkg_check_modules(GST REQUIRED gstreamer-1.0)
pkg_check_modules(GIOUNIX REQUIRED gio-unix-2.0)
pkg_check_modules(X11 x11)
pkg_check_modules(APPIND ayatana-appindicator3-0.1)

add_executable(clipharbor
  src/main.cpp
  src/config.cpp
  src/recorder.cpp
  src/portal.cpp
  src/audio.cpp
  src/region_selector.cpp
  src/screenshot.cpp
  src/shortcuts.cpp
  src/tray.cpp
  src/main_window.cpp
  src/zoom_tracker.cpp
  src/zoom_export.cpp
  src/evdev_click.cpp
  src/click_sound.cpp
  src/camera.cpp
  src/border.cpp
)

target_include_directories(clipharbor PRIVATE
  ${GTK3_INCLUDE_DIRS}
  ${GST_INCLUDE_DIRS}
  ${GIOUNIX_INCLUDE_DIRS}
)

target_link_libraries(clipharbor PRIVATE
  ${GTK3_LIBRARIES}
  ${GST_LIBRARIES}
  ${GIOUNIX_LIBRARIES}
)

target_compile_options(clipharbor PRIVATE
  -Wall
  -Wextra
  -Wno-unused-parameter
)

target_compile_definitions(clipharbor PRIVATE
  WR_VERSION="${PROJECT_VERSION}"
)

if(X11_FOUND)
  target_compile_definitions(clipharbor PRIVATE WR_HAVE_X11=1)
  target_include_directories(clipharbor PRIVATE ${X11_INCLUDE_DIRS})
  target_link_libraries(clipharbor PRIVATE ${X11_LIBRARIES})
else()
  message(WARNING "libx11-dev not found: global shortcuts disabled")
endif()

if(APPIND_FOUND)
  target_compile_definitions(clipharbor PRIVATE WR_HAVE_APPINDICATOR=1)
  target_include_directories(clipharbor PRIVATE ${APPIND_INCLUDE_DIRS})
  target_link_libraries(clipharbor PRIVATE ${APPIND_LIBRARIES})
else()
  message(WARNING "libayatana-appindicator3-dev not found: tray icon disabled")
endif()

include(GNUInstallDirs)

install(TARGETS clipharbor
  RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
)

install(FILES data/clipharbor.desktop
  DESTINATION ${CMAKE_INSTALL_DATADIR}/applications
)

install(FILES data/clipharbor.svg
  DESTINATION ${CMAKE_INSTALL_DATADIR}/icons/hicolor/scalable/apps
)

install(FILES LICENSE
  DESTINATION ${CMAKE_INSTALL_DATADIR}/doc/clipharbor
)

# Libraries for smart zoom
pkg_check_modules(GSTZOOM REQUIRED gstreamer-app-1.0 gstreamer-video-1.0)
target_include_directories(clipharbor PRIVATE ${GSTZOOM_INCLUDE_DIRS})
target_link_libraries(clipharbor PRIVATE ${GSTZOOM_LIBRARIES})
configure_file(clips.py clips.py COPYONLY)
install(FILES clips.py DESTINATION share/clipharbor)
install(FILES LICENSE-tools DESTINATION share/doc/clipharbor)
