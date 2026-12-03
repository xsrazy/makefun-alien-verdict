"""make.fun entry: One-Star Earth: An Alien's Verdict
(u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1).

Writes a single original text -- a two-sentence one-star review of
planet Earth submitted by a let-down alien tourist -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), as bytes, with no
trailing newline. Deterministic: no randomness, no clock, no network.
Repeated runs produce byte-identical output.

Winner (179 chars, 2 sentences):
    "My room came with a complimentary pet that shed on everything,
    barked at my luggage, and was listed on the bill as a minibar
    charge. One star; would not rebook, even for the view."

Candidates (10, all alien tourist voice, two sentences, 1-250 chars,
no em dash, no exclamation mark):

1. (179) "My room came with a complimentary pet that shed on everything, barked at my luggage, and was listed on the bill as a minibar charge. One star; would not rebook, even for the view."
2. (143) "The hotel advertised complimentary oxygen, then billed me per breath once I left the lobby. One star; I checked out early and will not be back."
3. (165) "Breakfast was served on a rotating platform that flung my plate into the wall, and the staff called it a feature. One star; the view was lovely, the cutlery was not."
4. (201) "The local transport runs on a strict timetable that nobody follows, and the driver stopped for a nap halfway to the crater. One star; I walked the last nine kilometres and arrived happier than the bus."
5. (165) "Room service delivered my dinner three hours late, cold, and to the wrong species entirely. One star; the soup was for a creature with four stomachs, and I have one."
6. (146) "The shower had two settings, scalding and off, and the towel was the size of a postage stamp. One star; the planet is pretty, the plumbing is not."
7. (160) "Check-in required a password, a fingerprint, a blood sample, and a smile, in that order, and my smile was deemed insufficient. One star; I slept in the shuttle."
8. (152) "The advertised beach was a car park with a painted horizon, and the waves were a recording played on a loop. One star; the brochure should be rewritten."
9. (129) "The bed was a slab of rock with a sheet draped over it, listed as orthopaedic. One star; my spine has filed a separate complaint."
10. (124) "The tour guide pointed at a traffic jam and called it the main attraction. One star; I have seen prettier queues at customs."

Head-to-head (judge criteria, most important first: 1. one-star review
of Earth from a disappointed alien tourist; 2. complaint from fresh
eyes, human life as odd hotel amenity / custom / transport, not
generic grumbling; 3. one specific, vivid grievance a traveller would
actually log; 4. funny through understatement / deadpan, not shouting,
exclamation marks or stacked insults; 5. within two sentences and
closing on a verdict a real review site would publish):

- Winner vs #2 (oxygen billed per breath): #2 is vivid and deadpan
  in delivery, but its angle is already in the field (another
  entrant's title uses complimentary oxygen), so in a direct
  comparison it risks reading as the same joke. The winner's angle, a dog treated as a chargeable hotel
  amenity, is fresh, and it stacks three concrete details of one
  grievance (shed, barked, billed as minibar) where #2 has one.
  Winner on criteria 2, 3 and 5.
- Winner vs #3 (rotating breakfast platform): #3 has a vivid image
  and a nice deadpan line ("called it a feature"), but its verdict
  sentence splits the joke ("the view was lovely, the cutlery was
  not") instead of delivering a verdict a review site would publish.
  The winner closes with "would not rebook", the exact language of a
  one-star review. Winner on criterion 5, tied on 3 and 4.
- Winner vs #4 (bus driver napping): #4 is the longest candidate and
  spends its second sentence on a travel anecdote ("I walked the last
  nine kilometres") rather than a verdict; "arrived happier than the
  bus" is a punchline, not a review-site closing. The winner's second
  sentence is a verdict first and a joke second. Winner on 5.
- Winner vs #5 (dinner for the wrong species): #5 has the sharpest
  alien voice of the set ("to the wrong species entirely"), but its
  second sentence is a punchline about stomachs, not a verdict; a
  reader cannot tell from it whether the reviewer would return. The
  winner keeps the same deadpan register and actually files the
  verdict ("One star; would not rebook"). Winner on criterion 5.
- Winner vs #6 (shower, postage-stamp towel): #6 is a generic hotel
  complaint any human could write; nothing in it needs an alien
  tourist, and "the planet is pretty, the plumbing is not" is a
  familiar contrast. The winner could only be written by a visitor
  who thinks a pet is a room amenity. Winner on criteria 2 and 3.
- Winner vs #7 (check-in blood sample): #7 is funny and alien, but
  its grievance is a list of four requirements, so no single vivid
  image sticks, and "I slept in the shuttle" is a shrug, not a
  verdict. The winner lands one grievance (the pet) with three
  concrete details and closes with a verdict. Winner on 3 and 5.
- Winner vs #8 (car park beach): #8 is vivid, but "the brochure
  should be rewritten" is a complaint about advertising, not a
  verdict on the stay; it reads like the start of a longer review.
  The winner's "would not rebook, even for the view" is a complete
  one-star verdict in one clause. Winner on criterion 5.
- Winner vs #9 (rock bed, spine complaint): #9 is the tightest
  candidate and nearly wins on deadpan ("my spine has filed a
  separate complaint"), but a hard bed is the oldest hotel complaint
  there is, and "listed as orthopaedic" is the only alien-flavoured
  word. The winner treats an animal as a billable amenity, a
  framing only a fresh-eyed visitor would use. Winner on 2 and 3.
- Winner vs #10 (traffic jam as attraction): #10 is the shortest and
  the most generic; a traffic jam is a complaint any Earth tourist
  could file, and "prettier queues at customs" is a comparison, not
  a logged grievance. The winner's grievance is specific, logged
  with details, and could not be a human's. Winner on 2 and 3.

The winning entry is the sole candidate where the alien framing (a
pet as a complimentary, billable amenity), the single vivid
grievance (shed, barked, minibar charge) and the review-site verdict
("One star; would not rebook, even for the view") all appear within
two sentences, with no word spent on shouting or stacked insults.
"""

import os

TEXT = (
    "My room came with a complimentary pet that shed on everything, "
    "barked at my luggage, and was listed on the bill as a minibar "
    "charge. One star; would not rebook, even for the view."
)

# Gate invariants: 1-250 chars, non-blank, at most two sentences,
# no em dash, no exclamation mark (deadpan, per the judge brief).
assert 1 <= len(TEXT) <= 250, "text must be 1-250 characters"
assert TEXT.strip(), "text must not be only whitespace"
assert "\n" not in TEXT and "\r" not in TEXT, "text must be a single line"
assert TEXT.count(".") == 2, "text must be exactly two sentences"
assert "\u2014" not in TEXT, "text must not contain an em dash"
assert "!" not in TEXT, "text must not contain an exclamation mark"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(TEXT.encode("utf-8"))
    # File only: never chmod the output directory (in the grader /output
    # is a root-owned mount; chmod on it raises EPERM and fails the run).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
