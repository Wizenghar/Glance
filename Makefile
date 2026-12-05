# Paketler (RPM, DEB, AppImage) için sistem geneli kurulum.
#   make install PREFIX=/usr DESTDIR=paket-kökü
# Tek kullanıcılı kurulum ve geliştirme için ./install.sh kullanın.

PREFIX  ?= /usr/local
DESTDIR ?=
BINDIR   = $(DESTDIR)$(PREFIX)/bin
DATADIR  = $(DESTDIR)$(PREFIX)/share
APPID    = io.github.wizenghar.Glance
VERSION := $(shell sed -n 's/^VERSION = "\(.*\)"/\1/p' glance)

.PHONY: all install uninstall version

all:
	@echo "Derlenecek bir şey yok. Kurulum: make install PREFIX=/usr"

version:
	@echo $(VERSION)

install:
	install -Dm755 glance $(BINDIR)/glance
	install -d $(DATADIR)/glance/locale $(DATADIR)/glance/assets
	install -m644 locale/*.json $(DATADIR)/glance/locale/
	install -m644 assets/glance.svg assets/glance-symbolic.svg $(DATADIR)/glance/assets/
	install -Dm644 assets/glance.svg $(DATADIR)/icons/hicolor/scalable/apps/glance.svg
	install -Dm644 assets/glance-symbolic.svg $(DATADIR)/icons/hicolor/symbolic/apps/glance-symbolic.svg
	install -d $(DATADIR)/applications
	sed 's|@BIN@|glance|' glance.desktop > $(DATADIR)/applications/glance.desktop
	chmod 644 $(DATADIR)/applications/glance.desktop
	install -Dm644 glance.metainfo.xml $(DATADIR)/metainfo/$(APPID).metainfo.xml

uninstall:
	rm -f $(BINDIR)/glance $(DATADIR)/applications/glance.desktop \
	      $(DATADIR)/metainfo/$(APPID).metainfo.xml \
	      $(DATADIR)/icons/hicolor/scalable/apps/glance.svg \
	      $(DATADIR)/icons/hicolor/symbolic/apps/glance-symbolic.svg
	rm -rf $(DATADIR)/glance
