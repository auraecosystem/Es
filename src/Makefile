# Build the word data and Alvin application.

SUBDIRS = words alvin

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
