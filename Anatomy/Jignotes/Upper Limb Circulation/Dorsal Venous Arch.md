---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 349
---

# Dorsal Venous Arch

### Dorsal Venous Arch of the Hand

The dorsal venous arch (or dorsal venous network) is a prominent, interconnected plexus of superficial veins located within the loose [[superficial fascia]] on the dorsum of the hand. It plays a critical role in the venous drainage of the upper limb, acting as the primary collection network for deoxygenated blood returning from the hand and digits.

> [!warning] Diagram Alert
> schematic drawing showing the dorsal venous arch of the hand, its digital tributaries, and its continuation into the cephalic and basilic veins

#### Afferents (Tributaries)
The arch receives blood primarily from the digits and the palm. The tributaries converging to form and feed the dorsal venous arch include:
*   **Dorsal metacarpal veins (Three):** Formed by the union of dorsal digital veins originating from the adjacent sides of the index, middle, ring, and little fingers.
*   **Dorsal digital veins of the thumb (Two):** Drain the thumb and join the lateral aspect of the arch.
*   **Dorsal digital vein of the index finger (One):** Originates from the radial (lateral) side of the index finger.
*   **Dorsal digital vein of the little finger (One):** Originates from the ulnar (medial) side of the little finger.
*   **Perforating veins:** Blood from the palm courses around the margins of the hand and passes through the interosseous spaces via perforating veins to drain into the dorsal network. 

#### Efferents (Drainage)
The dorsal venous arch gives rise to the two major superficial veins of the upper limb:
*   **[[Cephalic vein]]:** Arises from the lateral (radial) end of the dorsal venous arch, receiving the digital veins from the thumb and the radial side of the index finger. It ascends through the anatomical snuffbox into the forearm.
*   **[[Basilic vein]]:** Arises from the medial (ulnar) end of the dorsal venous arch, receiving the digital vein from the ulnar side of the little finger. It ascends along the medial border of the forearm.

| Structure | Radial/Lateral Side | Ulnar/Medial Side |
| :--- | :--- | :--- |
| **Feeding Veins** | Dorsal digital veins of thumb & radial index finger | Dorsal digital vein of ulnar little finger |
| **Efferent Vein** | Cephalic vein | Basilic vein |

#### Functional Significance
The venous drainage of the hand is **predominantly dorsal**. Because the skin on the palmar surface is firmly attached to the underlying [[palmar aponeurosis]], pressure is drastically increased in the palm during gripping or clenching. 
*   Flexion and extension of the digits effectively compress the palmar digital veins. 
*   Because of the rich connections via oblique veins and perforating veins, this mechanical compression acts as a pump, continuously shunting venous blood from the palm to the dorsal venous arch. 
*   Therefore, firm gripping actions do not impede [[venous return]] from the hand.

#### Clinical Anatomy
*   **Intravenous Access:** Because the superficial veins on the dorsum of the hand are visibly prominent and easily accessible, the dorsal venous arch is frequently utilized as a primary site for venipuncture and intravenous infusions (IV cannulation).
*   **Making Veins Prominent:** To facilitate venous access, these veins can be engorged by applying a tourniquet to the forearm and instructing the patient to repeatedly clench and release their fist. This exercise increases the flow of blood from the deep palmar venous plexuses to the dorsal surface, making the arch visibly distended.
*   **Skin Mobility:** The skin over the dorsum of the hand is loose and lacks the tight septal attachments seen in the palm. Consequently, [[edema]] (swelling) from trauma, intravenous fluid extravasation, or systemic fluid retention accumulates prominently on the back of the hand.

> **Mnemonic for Efferent Veins of the Dorsal Venous Arch:**
> *“**L**ateral is **C**ephalic, **M**edial is **B**asilic”* -> **L**ittle **C**hildren **M**ake **B**ubbles.
> *   **L**ateral end → **C**ephalic vein
> *   **M**edial end → **B**asilic vein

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
