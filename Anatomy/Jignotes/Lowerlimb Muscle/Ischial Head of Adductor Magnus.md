---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 898
---

# Ischial Head of Adductor Magnus

**Overview**
The [[adductor magnus]] is the largest and most powerful muscle of the medial compartment of the thigh. It is classically categorized as a *hybrid muscle* (or composite muscle) because it is formed by the fusion of two different embryological components, each with its own distinct nerve supply and primary action. The muscle is divided into an adductor part and a hamstring (ischial) part. The **ischial head** constitutes the hamstring component of this massive structure. 

**Origin, Insertion, Nerve Supply, and Action**

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the inferolateral part of the ischial tuberosity. |
| **Insertion** | Descends almost vertically to insert into the adductor tubercle located on the medial condyle of the femur. |
| **Nerve Supply** | Tibial part of the [[sciatic nerve]] (Root values: L4, L5, S1, S2, S3). |
| **Action** | Chiefly causes extension of the thigh at the hip joint and assists in flexion of the leg at the knee joint. |

**Key Anatomical Relations and Features**
*   **Hamstring Characteristics:** The ischial head shares the defining traits of the true hamstring muscles of the posterior thigh:
    1.  It originates from the ischial tuberosity.
    2.  It is innervated by the tibial division of the sciatic nerve.
    3.  It functions primarily as a hip extensor.
*   **The Adductor Hiatus:** A prominent tendinous gap exists between the insertion of the adductor part (along the linea aspera and medial supracondylar line) and the insertion of the ischial head (at the adductor tubercle). This crucial opening serves as a gateway, allowing the femoral artery and vein to pass from the anterior compartment of the thigh into the popliteal fossa, where their names change to the popliteal vessels.
*   **Compartment Dynamics:** Although physically situated in the medial (adductor) compartment, the ischial head is functionally and neurologically integrated with the posterior (flexor) compartment.

> [!warning] Diagram Alert
> posterior view of the thigh showing the origin and insertion of the ischial head of the adductor magnus and the adductor hiatus

**Clinical Anatomy**
*   **Muscle Testing:** The extension function of the ischial head is evaluated clinically along with the other hamstrings. The patient is placed in a prone position and asked to flex the knee or extend the hip against the physician's resistance, allowing the muscle bellies to be palpated. 
*   **Vascular Vulnerability:** Because the femoral vessels pass directly through the tendinous arch formed partly by the ischial head's insertion, severe spasms of the adductor magnus or fractures of the distal femur (supracondylar fractures) can occasionally compress or compromise these critical vessels.

**Mnemonic**
To remember the dual nature and nerve supply of the Adductor Magnus:
*   **AM is AM/PM**: **A**dductor **M**agnus = **A**nterior/Adductor part (Obturator nerve) + **P**osterior **M**uscle/Hamstring part (Sciatic nerve).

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
