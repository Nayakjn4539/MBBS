---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 329
---

# Dorsal Subaponeurotic Space

The dorsal subaponeurotic space (also referred to as the dorsal subtendinous space) is one of the important fascial spaces of hand located on the dorsum of hand. Along with the palmar spaces, these fascial spaces are of significant surgical and clinical importance because they can become infected and distended with pus. 

There are two primary fascial spaces on the dorsal aspect of the hand:
1.  **[[Dorsal subcutaneous space]]**: Located immediately deep to the loose skin of the dorsum of hand. 
2.  **Dorsal subaponeurotic space**: Located deeper, existing as a potential space between the fascial layers and tendons.

#### Anatomical Boundaries

The dorsal subaponeurotic space is sandwiched between the major extensor mechanisms and the bony framework of the hand. 

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Superficial (Roof)** | Formed by the extensor tendons of the digits, which are united to one another by a thin connecting aponeurosis. |
| **Deep (Floor)** | Formed by the dorsal surfaces of the metacarpal bones and the intervening dorsal interossei muscles. |

> [!warning] Diagram Alert
> cross section of the hand demonstrating the dorsal subaponeurotic space located between the superficial extensor tendons and the deep metacarpal bones

#### Structural Relations and Features

*   **Superficial Compartment:** The skin over the dorsum of hand is exceptionally loose, allowing it to be easily pinched and lifted off the underlying structures. Directly beneath this lies the dorsal subcutaneous space. 
*   **Deep Compartment:** Beneath the dorsal subcutaneous space lies the deep fascia and the extensor tendons. The dorsal subaponeurotic space is the defined cleft that separates these gliding extensor tendons from the rigid metacarpal bones underneath.

#### Applied and Clinical Anatomy 

*   **Space Infections**: The arrangement of fascia and fascial septa creates enclosed potential spaces. If pathogens enter the dorsum of hand (e.g., through a puncture wound, abrasion, or downward spread of infection), pus can collect within the dorsal subaponeurotic space. 
*   **[[Edema]] and Swelling**: Because the skin on the dorsum of the hand is highly distensible and loose, fluid (edema) or pus rapidly accumulates here. Even when an infection originates in the palmar aspect of the hand, the lymphatic drainage and tissue compliance often cause the most prominent swelling to appear on the dorsum of hand. 

#### Easy to Remember Mnemonic

To remember the arrangement of layers from superficial to deep on the dorsum of the hand, use the mnemonic:
**S**ome **S**tudents **T**hink **S**urgery **B**ites

*   **S**kin (loose)
*   **S**ubcutaneous space (dorsal subcutaneous space)
*   **T**endons (joined by thin aponeurosis)
*   **S**ubaponeurotic space (dorsal subaponeurotic space)
*   **B**ones (metacarpal bones)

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
