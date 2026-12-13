# EnglishScript repository entry point.

SUBDIRS = src

.PHONY: all clean test

all:
	@set -eu; for dir in $(SUBDIRS); do \
		echo "Building $$dir..."; \
		$(MAKE) -C "$$dir" all; \
	done

clean:
	@set -eu; for dir in $(SUBDIRS); do \
		echo "Cleaning $$dir..."; \
		$(MAKE) -C "$$dir" clean; \
	done

test:
	@set -eu; for dir in $(SUBDIRS); do \
		echo "Testing $$dir..."; \
		$(MAKE) -C "$$dir" test; \
	done
