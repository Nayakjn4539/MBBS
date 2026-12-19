---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 151
---

# Wrist Blocks

# WRIST BLOCKS IN REGIONAL ANAESTHESIA

Wrist blocks are a highly effective, low-risk regional anaesthesia technique used primarily for minor surgical procedures of the hand and fingers, or as a reliable rescue supplement for an incomplete or patchy brachial plexus block. By targeting the terminal nerves at the level of the wrist, anaesthesiologists can provide profound anaesthesia without paralyzing the entire upper extremity. 

A complete wrist block requires the blockade of three major terminal nerves: the **Median Nerve**, the **Ulnar Nerve**, and the **Radial Nerve**.

### Key Clinical Indications
*   Soft tissue surgeries of the hand and fingers (e.g., carpal tunnel release, ganglion cyst excision).
*   Supplementation of an incomplete brachial plexus block (e.g., missed ulnar nerve in an interscalene block).
*   When prolonged motor block of the proximal arm is undesirable.

***

### 1. Median Nerve Block

The median nerve originates from the lateral and medial cords of the brachial plexus. By the time it reaches the wrist, it provides essential sensory and motor functions to the hand. 

*   **Anatomical Landmarks:** At the level of the proximal wrist flexion crease, the median nerve lies directly deep to the palmaris longus tendon within the carpal tunnel. It is sandwiched between the tendons of the palmaris longus and the flexor carpi radialis.
*   **Sensory Distribution:** Provides sensation to the palmar aspect of the thumb, index, middle, and the radial half of the ring finger, as well as the lateral palm.
*   **Motor Function:** Innervates the thenar muscles (controlling thumb opposition) and the first and second lumbricals.
*   **Injection Technique:** The needle is inserted perpendicularly or angled slightly proximally between the palmaris longus and flexor carpi radialis tendons. After passing the fascia, 4 to 8 mL of local anaesthetic is injected to bathe the nerve.

**Funny & Easy Mnemonic:** 
**P**lease **M**eet **F**or **C**offee **R**ightaway!
Going from medial to lateral at the wrist crease, the structures are:
**P**almaris longus tendon
**M**edian nerve (Right in the middle!)
**F**lexor **C**arpi **R**adialis tendon

***

### 2. Ulnar Nerve Block

The ulnar nerve is the continuation of the medial cord of the brachial plexus. It is the primary motor nerve of the hand.

*   **Anatomical Landmarks:** At the wrist, the ulnar nerve is located lateral (and slightly deep) to the flexor carpi ulnaris tendon and lies strictly medial to the ulnar artery, close to the ulnar styloid process.
*   **Sensory Distribution:** Provides sensation to the palmar and dorsal aspects of the 5th digit (pinky) and the medial (ulnar) half of the 4th digit (ring finger).
*   **Motor Function:** Supplies the majority of the intrinsic muscles of the hand, except for the thenar muscles and the first two lumbricals (which are supplied by the median nerve).
*   **Injection Technique:** The needle is inserted just lateral (radial) to the flexor carpi ulnaris tendon, taking care to palpate and avoid the ulnar artery. A volume of 4 to 8 mL of local anaesthetic is deposited circumferentially around the nerve.

**Funny & Easy Mnemonic:**
**U**lnar is **U**nder the **F-C-U** and inside the **U**lnar Artery. 
Always remember that the artery is the lateral shield, so you inject medial to the pulse but lateral to the tendon!

***

### 3. Radial Nerve Block

The radial nerve is the terminal branch of the posterior cord. Unlike the median and ulnar nerves, the radial nerve at the wrist is entirely sensory, as it has already given off its deep motor branches in the proximal forearm.

*   **Anatomical Landmarks:** The superficial branch of the radial nerve emerges from underneath the brachioradialis muscle and courses superficially over the anatomical snuff box. 
*   **Sensory Distribution:** Provides sensation to the radial aspect of the dorsal wrist and the dorsal aspect of the lateral three and a half digits (thumb, index, middle, and radial half of the ring finger).
*   **Injection Technique:** Because the radial nerve arborizes into multiple fine branches right above the wrist, a targeted single injection is difficult. Instead, a *field block* is performed. Approximately 8 to 10 mL of local anaesthetic is injected subcutaneously in a band extending from the radial artery anteriorly to the extensor carpi radialis tendon posteriorly, just proximal to the anatomical snuff box.

**Funny & Easy Mnemonic:**
The Radial nerve wears a **Bracelet over the Snuffbox**.
Since it branches out like jewelry, you must inject a "bracelet" of fluid (subcutaneous field block) rather than a single pinpoint shot!

***

### Summary Reference Table for Wrist Blocks

| Target Nerve | Anatomic Landmarks | Sensory Area Anesthetized | Block Technique & Volume |
| --- | --- | --- | --- |
| **Median Nerve** | Between **Palmaris longus** and **Flexor carpi radialis** tendons at the proximal wrist crease. | Palmar aspect of thumb, index, middle, and radial half of ring finger.<br><br><ul><li>Lateral palm</li></ul> | Insert needle between the two tendons.<br><br>Inject **4–8 mL** of local anaesthetic. |
| **Ulnar Nerve** | Lateral to **Flexor carpi ulnaris** tendon.<br>Medial to the **Ulnar artery**. | Palmar and dorsal aspect of 5th digit and ulnar half of 4th digit.<br><br><ul><li>Medial palm</li></ul> | Insert needle under the FCU tendon, avoiding the ulnar pulse.<br><br>Inject **4–8 mL** of local anaesthetic. |
| **Radial Nerve** | Proximal to the **Anatomical snuff box**.<br>Superficial tissue over the radial styloid. | Dorsal aspect of thumb, index, middle, and radial half of ring finger.<br><br><ul><li>Dorsal radial wrist</li></ul> | Subcutaneous **Field Block** from the radial artery to the extensor carpi radialis tendon.<br><br>Inject **8–10 mL** of local anaesthetic. |

### Important Clinical Pearls
*   **Vascular Caution:** Both the median and ulnar nerves lie in close proximity to major vascular structures (ulnar artery for the ulnar nerve, and radial artery for the radial nerve). Always aspirate before injecting to prevent local anaesthetic systemic toxicity (LAST).
*   **Epinephrine Use:** Be highly cautious when using epinephrine-containing local anaesthetics near the wrist. While the traditional dogma of avoiding vasoconstrictors in "end arteries" (fingers) is evolving, large volumes of epinephrine injected near the digital vessels can still compromise perfusion. Plain solutions like 1% to 2% Lidocaine or 0.5% Bupivacaine are routinely preferred.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
