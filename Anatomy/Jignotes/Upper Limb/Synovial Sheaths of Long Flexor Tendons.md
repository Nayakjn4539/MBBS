---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 316
---

# Synovial Sheaths of Long Flexor Tendons

The [[synovial sheaths]] of the upper limb are specialized tubular structures that surround the long flexor tendons as they pass through the narrow [[carpal tunnel]] deep to the [[flexor retinaculum]]. Their primary function is to facilitate smooth, frictionless gliding of the tendons during the movements of the wrist and fingers. 

The flexor tendons are enveloped by three main sets of synovial sheaths:
1. **Common flexor synovial sheath** (also known as the **Ulnar bursa**)
2. **Synovial sheath of the tendon of flexor pollicis longus** (also known as the **[[Radial bursa]]**)
3. **[[Digital synovial sheaths]]**

> [!warning] Diagram Alert
> Illustration showing the flexor retinaculum, ulnar bursa, radial bursa, and the digital synovial sheaths in the palmar aspect of the hand

#### Ulnar Bursa (Common Flexor Synovial Sheath)
The ulnar bursa provides a common synovial envelope for the long flexor tendons of the fingers.
*   **Tendons Enclosed:** The tendons of the [[flexor digitorum superficialis]] (FDS) and [[flexor digitorum profundus]] (FDP).
*   **Structure:** It features a parietal layer that lines the walls of the carpal tunnel and a visceral layer closely applied to the tendons, creating an invaginated appearance from the lateral side.
*   **Proximal Extent:** It extends proximally into the forearm for about 2.5 cm to 7.5 cm above the flexor retinaculum (or the lower transverse crease of the wrist). Here, its medial border corresponds roughly to the lateral edge of the [[flexor carpi ulnaris]] tendon, and its lateral border corresponds to the [[palmaris longus]] tendon.
*   **Distal Extent:** The bursa becomes narrower deep to the flexor retinaculum and broadens out below it. The majority of the bursa terminates at the level of the upper transverse creases of the palm (the middle of the metacarpal shafts). 
*   **Digital Continuity:** Importantly, the lower medial end of the ulnar bursa is completely continuous with the digital synovial sheath of the little finger.

#### Radial Bursa (Synovial Sheath of Flexor Pollicis Longus)
The radial bursa is a separate, narrow tube dedicated entirely to the thumb.
*   **Tendon Enclosed:** The tendon of the [[flexor pollicis longus]] (FPL).
*   **Extent:** Superiorly, it is coextensive with the ulnar bursa in the forearm and wrist. Inferiorly, it extends completely through the thumb to terminate at the base of the distal phalanx of the thumb (distal crease).
*   **Digital Continuity:** The radial bursa is continuous with the digital synovial sheath of the thumb.

#### Digital Synovial Sheaths
The digital synovial sheaths enclose the flexor tendons within the fingers and line the fibrous flexor sheaths.
*   **Index, Middle, and Ring Fingers:** The synovial sheaths for the 2nd, 3rd, and 4th digits are entirely separate and independent. They extend from the necks of the metacarpal bones (which corresponds roughly to the lower transverse crease of the palm) to the bases of the terminal phalanges.
*   **Little Finger and Thumb:** As noted above, the sheath of the little finger is continuous proximally with the ulnar bursa, and the sheath of the thumb is continuous with the radial bursa.

| Feature | Ulnar Bursa | Radial Bursa | Digital Synovial Sheaths (Digits 2-4) |
| :--- | :--- | :--- | :--- |
| **Tendons Enclosed** | Flexor digitorum superficialis & Flexor digitorum profundus | Flexor pollicis longus | Digital portions of FDS and FDP |
| **Proximal Extent** | ~2.5 - 7.5 cm into forearm | Coextensive with ulnar bursa in forearm | Necks of the metacarpal bones |
| **Distal Extent** | Mid-palm (except little finger) | Distal phalanx of thumb | Bases of the terminal phalanges |
| **Continuity** | Continuous with little finger sheath | Continuous with thumb sheath | Blindly ending proximally (Independent) |

#### Vincula Tendinum (Vincula Longa and Brevia)
The flexor tendons are connected to the phalanges by specialized synovial folds called vincula tendinum, which represent the remnants of the mesotendon.
*   **Function:** Their specialized arrangement carries blood vessels and loose fascial plexuses to supply the avascular tendons at specific points.
*   **[[Vincula Brevia]]:** These are short folds attached to the deep surfaces of the tendons near their insertions. There are typically two in each finger (one attaching the FDP near the distal interphalangeal joint, and a proximal one deep to the FDS at the proximal interphalangeal joint).
*   **[[Vincula Longa]]:** These are filiform (thread-like) folds. Usually, two attach to each superficial tendon and one to each deep tendon.

#### Clinical Anatomy

*   **Spread of Infection (Tenosynovitis):** The anatomical arrangement of the synovial sheaths is highly significant surgically. Infections in the index, middle, or ring fingers generally remain localized to their independent digital synovial sheaths. However, infections of the little finger or thumb are much more dangerous because they can spread rapidly along the continuous ulnar bursa or radial bursa into the palm, and ascend up to 2.5 cm above the wrist into the forearm.
*   **Compound Palmar Ganglion:** An infection of the ulnar bursa can produce an hour-glass swelling characterized by one swelling in the palm and another in the distal forearm. The constriction in the middle is caused by the overlying rigid flexor retinaculum. 
*   **[[Space of Parona]] Involvement:** Infections from the ulnar bursa or radial bursa can rupture and spread deeply into the forearm space of Parona, a rectangular potential space situated deep in the lower forearm just above the wrist, leading to severe deep forearm infections.
*   **[[Carpal Tunnel Syndrome]]:** Inflammation and swelling of the synovial sheaths within the carpal tunnel can lead to severe compression of the [[median nerve]], resulting in motor, sensory, and trophic deficits in the hand.

> **Mnemonic to remember which fingers share bursa continuity:**
> *"**T**he **R**adial bursa tracks the **T**humb, the **U**lnar bursa unites the p**U**nny pinky."*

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
