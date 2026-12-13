# The EnglishScript programming language - for Artificial Intelligence.
#
# Copyright (C) 2016 Tommi Manttari
#
# This library is free software; you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as
# published by the Free Software Foundation; either version 2.1 of the
# License, or (at your option) any later version.
#
# This library is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
# Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public
# License along with this library; if not, write to the Free Software
# Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.

VERSION = 4

SHELL := /bin/bash

ROOT = ../..
ifndef ES_INCLUDE_PATH
ES_INCLUDE_PATH = $(ROOT)/../es/src/es/include
endif
ifndef ES_LIBRARY_PATH
ES_LIBRARY_PATH = $(ROOT)/../es/lib
endif
ifndef ES_DATA_PATH
ES_DATA_PATH = $(ROOT)/../english-script/data
endif
ifndef ES_PATH
ES_PATH = $(ROOT)/../es/bin
endif

ifdef MEMCHECK
MEMCHECKER = valgrind --error-exitcode=1 --leak-check=full --show-leak-kinds=all --num-callers=50
else
MEMCHECKER =
endif

ESC = LD_LIBRARY_PATH=$(ES_LIBRARY_PATH):$(ROOT)/../tmmath/lib ES_DATA_PATH=$(ES_DATA_PATH) $(MEMCHECKER) $(ES_PATH)/es-c
ESTEST = LD_LIBRARY_PATH=$(ES_LIBRARY_PATH):$(ROOT)/../tmmath/lib ES_DATA_PATH=$(ES_DATA_PATH) $(MEMCHECKER) $(ES_PATH)/es-test
AI_NAME = alvin
ES_INCS = $(ES_INCLUDE_PATH) -I es
ES_SRC = es/main.es
ES_TARGET = $(ROOT)/bin/$(AI_NAME).eso

TEST_LISTS = \
  tests/tests.lst

TESTS = \
  tests/main.test \
  tests/intro_video.test \
  tests/select_image.test \
  tests/news_skill.test \
  tests/take_picture.test \
  tests/reminder_skill.test \
  tests/time_skill.test \
  tests/call_skill.test \
  tests/usa_presidents.test \
  tests/robot_init_move.test \
  tests/robot_register_move_to.test \
  tests/robot_take_something.test \
  tests/robot_give_something.test \
  tests/robot_exercises.test \
  tests/robotics_exercises.test \
  tests/robot_story.test

TESTS2 = \
  tests/words.test

ifdef DEBUG
DEBUG_TARGET = /dev/stdout
else
DEBUG_TARGET = /dev/null
endif

INC = es/*.es

.PHONY: all test memtest apply release clean $(TESTS) $(TESTS2)

all: $(ES_TARGET)

%.test:
	@echo "RUNNING TEST SCRIPT $@"
	@$(ESTEST) -r -3 -b -s $@ $(ES_TARGET) > $(DEBUG_TARGET)
	@echo "TESTING $@ OK"

$(ES_TARGET): $(ES_SRC) $(INC)
	$(ESC) --app-version=$(VERSION) -I . -I $(ES_INCS) $< -o $@ > /dev/null

test: $(ES_TARGET) $(TESTS) $(TESTS2)

memtest:
	$(MAKE) MEMCHECK=1 test

apply: $(ES_TARGET)
	cp $(ES_TARGET) ../../../aalvin/app/src/main/assets/alvin.eso

release: $(ES_TARGET)
	cp $(ES_TARGET) releases/alvin.$(VERSION).eso
	@set -u; \
	TESTS_OK=1; \
	REL=2; \
	while [ "$$REL" -lt "$(VERSION)" ]; do \
		echo "TESTING UPDATE FOR REL $$REL"; \
		INPUTS=""; \
		NREL=$$((REL + 1)); \
		while [ "$$NREL" -le "$(VERSION)" ]; do \
			INPUTS="$$INPUTS -i updates/$$NREL.es"; \
			NREL=$$((NREL + 1)); \
		done; \
		for TEST_LIST in $(TEST_LISTS); do \
			while IFS= read -r line || [ -n "$$line" ]; do \
				[ -n "$$line" ] || continue; \
				echo "RUNNING TEST SCRIPT $$line"; \
				if ! $(MEMCHECKER) $(ESTEST) -r -3 -b -s $$INPUTS tests/"$$line" releases/alvin.$$REL.eso > $(DEBUG_TARGET); then \
					echo "TESTING $$line AGAINST REL $$REL FAIL"; \
					TESTS_OK=0; \
				fi; \
			done < "$$TEST_LIST"; \
		done; \
		REL=$$((REL + 1)); \
	done; \
	if [ "$$TESTS_OK" -eq 1 ]; then \
		echo "TESTS OK"; \
	else \
		echo "TESTS FAILED"; \
		exit 1; \
	fi

clean:
	rm -f $(ES_TARGET)
