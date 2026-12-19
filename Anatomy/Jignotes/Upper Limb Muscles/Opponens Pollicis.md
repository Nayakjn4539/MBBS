---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 412
---

# Opponens Pollicis

### Anatomy of Opponens Pollicis 

The opponens pollicis is a short, intrinsic muscle of the hand that belongs to the thenar eminence. It forms the deeper lamina of the thenar muscle group, situated deep to the [[abductor pollicis brevis]] and the [[flexor pollicis brevis]].

#### Attachments and Innervation
| Muscle Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the [[flexor retinaculum]] and the crest of the [[trapezium]]. |
| **Insertion** | Inserts into the lateral border and the lateral half of the palmar surface of the first metacarpal bone. |
| **Nerve Supply** | Innervated by the recurrent branch of the median nerve (Root value: C8, T1). |

#### Actions and Functions
* **Primary Movement**: It produces opposition of the thumb.
* **Biomechanics**: It draws the first metacarpal bone anteriorly and rotates it medially across the palm. This unique medial rotation brings the pad of the thumb into direct contact with the pads of the other fingers, a movement critical for grasping and precise pinch functions.

> [!warning] Diagram Alert
> anatomical drawing of the palmar surface of the hand showing the origin and insertion of the opponens pollicis deep to the superficial thenar muscles

#### Clinical Examination
To clinically test the integrity and strength of the opponens pollicis, the physician instructs the patient to touch the proximal phalanx of the 2nd through 5th digits with the tip of their thumb against resistance. Inability to perform this action indicates a deficit in the muscle or its innervating nerve.

#### Clinical Anatomy and Pathologies
* **[[Carpal Tunnel Syndrome]]**: The [[median nerve]] passes through the [[carpal tunnel]] beneath the flexor retinaculum. Compression here impairs nerve conduction to the [[thenar muscles]], including the opponens pollicis. This results in progressive wasting of the thenar eminence, loss of opposition capability, and causes the characteristic ape-like hand deformity (or monkey-like thumb deformity).
* **Traumatic Injury**: The recurrent branch of the median nerve has a relatively superficial course at the base of the thenar eminence. It is notoriously vulnerable to severance from knife wounds or glass lacerations, which will acutely paralyze the opponens pollicis and severely impair hand function. 

#### Mnemonic
To remember the intrinsic muscles of the hand that are innervated by the median nerve, use the easily memorable **LOAF** mnemonic:
* **L** - [[Lumbricals]] (1st and 2nd)
* **O** - **Opponens pollicis**
* **A** - Abductor pollicis brevis
* **F** - Flexor pollicis brevis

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
