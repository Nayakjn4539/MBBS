---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 856
---

# Intermediate Cutaneous Nerve of Thigh

### Origin and Root Value
*   **Parent Nerve:** The intermediate cutaneous nerve of the thigh arises from the anterior division of the [[femoral nerve]].
*   **Spinal Root Value:** It carries fibers from the ventral primary rami of the **L2 and L3** spinal nerves.

### Course and Relations
*   **Initial Course:** After branching from the femoral nerve in the upper thigh (about 2.5 cm below the inguinal ligament), it travels downwards.
*   **Fascial Piercing:** It pierces the deep fascia (fascia lata) of the thigh at approximately the junction of the upper one-third and middle one-third of the thigh. This penetration usually occurs about 8 cm below the inguinal ligament.
*   **Branching Pattern:** It may pierce the fascia as a single trunk that quickly divides into two, or it may emerge already divided as two distinct branches.
*   **Muscular Relations:** The lateral branch of the nerve frequently pierces the sartorius muscle on its way to the surface, and in some cases, it may even provide motor innervation to it.

> [!warning] Diagram Alert
> flowchart showing the anterior division of the femoral nerve giving rise to the intermediate and medial cutaneous nerves of the thigh

### Distribution and Innervation
*   **Cutaneous Supply:** The branches descend vertically along the front of the thigh, supplying a strip of skin over the anterior aspect extending from the sartorius muscle down as far as the knee.
*   **Terminal Network:** Distally, the nerve endings merge into the peripatellar plexus, providing sensory coverage around the knee joint.

### Communications
*   As it descends, the lateral branch of the intermediate cutaneous nerve communicates directly with the femoral branch of the [[genitofemoral nerve]].

### Quick Review Table
| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Anterior division of the femoral nerve |
| **Spinal Segments** | L2, L3 |
| **Area Supplied** | Skin over the anterior thigh down to the knee |
| **Key Muscle Pierced** | Sartorius muscle (frequently the lateral branch) |
| **Terminal Anastomosis** | Peripatellar plexus |

*Mnemonic:* To remember the cutaneous branches of the anterior division of the femoral nerve, think: **"I M"** (I am)  
*   **I**ntermediate cutaneous nerve of the thigh  
*   **M**edial cutaneous nerve of the thigh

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
