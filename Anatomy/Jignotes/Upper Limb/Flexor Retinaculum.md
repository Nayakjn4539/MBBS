---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 314
---

# Flexor Retinaculum

### Flexor Retinaculum of the Upper Limb

**Definition and Overview**
The flexor retinaculum (also known as the transverse carpal ligament) is a strong, thickened fibrous band that bridges the anterior concavity of the carpus. It acts as a tie-beam, converting the bony carpal arch into a fibro-osseous tunnel known as the [[carpal tunnel]]. Structurally, it is a specialized modification of the [[deep fascia]] of the hand.

> [!warning] Diagram Alert
> Transverse section of the wrist showing the flexor retinaculum bridging the carpal bones to form the carpal tunnel, illustrating the structures passing superficial and deep to it

### Attachments

*   **Medial Attachments:** It firmly attaches to the pisiform bone and the hook of hamate. 
*   **Lateral Attachments:** It attaches to the tubercle of scaphoid and the crest of trapezium. 

**Special Slips of the Retinaculum**
The flexor retinaculum contains a superficial slip medially and a deep slip laterally.
*   *Medial superficial slip:* The [[ulnar nerve]] and ulnar vessels course deep to this specific superficial slip before entering the palm.
*   *Lateral deep slip:* The tendon of the [[flexor carpi radialis]] runs between the two lateral slips, situated superficial to the deep slip.

### Relations and Transiting Structures

Understanding the structures that pass superficial and deep to the flexor retinaculum is highly tested and essential for localizing wrist injuries. 

| Superficial Structures (Outside Carpal Tunnel) | Deep Structures (Inside Carpal Tunnel) |
| :--- | :--- |
| Tendon of [[palmaris longus]] | Main trunk of the [[median nerve]] |
| Palmar cutaneous branch of the median nerve | Four tendons of [[flexor digitorum superficialis]] |
| Palmar cutaneous branch of the ulnar nerve | Four tendons of [[flexor digitorum profundus]] |
| Ulnar artery (and ulnar vessels) | Tendon of [[flexor pollicis longus]] |
| Main trunk of the ulnar nerve | Ulnar bursa and [[radial bursa]] |

*Note:* The anterior surface of the flexor retinaculum also serves as a critical origin point for the intrinsic [[thenar muscles]] and hypothenar muscles of the hand.

> **Mnemonic for Bony Attachments of Flexor Retinaculum:**
> **P**lease **T**ake **H**ome **C**hocolate
> * **P**isiform bone
> * **T**ubercle of scaphoid
> * **H**ook of hamate
> * **C**rest of trapezium

> **Mnemonic for Superficial Structures (Medial to Lateral):**
> **U**ncle's **U**mbrella **P**rotects **M**y **P**alm
> * **U**lnar nerve
> * **U**lnar artery 
> * **P**almar cutaneous branch of Ulnar nerve
> * **P**almaris longus tendon
> * **P**almar cutaneous branch of Median nerve

### Surface Marking
The flexor retinaculum can be projected onto the skin by plotting and joining four distinct landmarks on the wrist:
1.  Pisiform bone
2.  Tubercle of scaphoid
3.  Hook of hamate
4.  Crest of trapezium

The upper border is concave upwards and is marked by joining the first two points. The lower border is concave downwards and is marked by joining the last two points. 

### Clinical Anatomy

#### [[Carpal Tunnel Syndrome]] (CTS)
*   **Pathogenesis:** This common neuropathy occurs due to the compression of the median nerve within the tight, unyielding space of the carpal tunnel beneath the flexor retinaculum. 
*   **Sensory Deficits:** Patients present with motor, sensory, vasomotor, and trophic symptoms. The hallmark is hypo-aesthesia (numbness/tingling) localized to the palmar aspect of the lateral 3½ digits.
*   **Motor Deficits:** Progressive compression results in denervation and wasting of the thenar eminence, leading to a flattened palm characteristic of an ape-like hand or monkey-like thumb deformity. 
*   **Key Diagnostic Nuance:** Sensation over the skin of the thenar eminence is notably *spared*. This happens because the palmar cutaneous branch of the median nerve branches off in the forearm and runs *superficial* to the flexor retinaculum, escaping compression.

#### Superficial Wrist Lacerations
*   A superficial, transverse cut over the flexor retinaculum is likely to sever the ulnar nerve, ulnar artery, palmaris longus tendon, and the palmar cutaneous branches of both the median and ulnar nerves. 
*   The main trunk of the median nerve generally escapes injury in shallow lacerations because it is well-protected deep inside the carpal tunnel.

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
