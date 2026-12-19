---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 190
---
# Monozygotic Twins

### Definition and Basic Characteristics
Monozygotic twins (maternal or identical twins) arise from the fertilization of a single ovum by a single spermatozoon, forming a single zygote. 
*   They share the **exact same genetic constitution**.
*   They are always of the **same sex**.
*   They are exactly alike in physical appearance, including the human leukocyte antigen (HLA) genes.

### Pathogenesis and Types of Monozygotic Twinning
The chorionicity (number of placentas/chorions) and amnionicity (number of amniotic sacs) depend entirely on the **timing of the embryonic split**. 

> [!warning] Diagram Alert
> flowchart showing the timeline of zygote splitting and the resulting chorionicity and amnionicity

#### 1. Early Blastomere Separation (Days 1–3)
*   **Mechanism:** Separation occurs during the first few cellular divisions, before the formation of the [[blastocyst]] (when cells are still totipotent).
*   **Result:** Each twin develops an independent chorionic sac and an independent amniotic sac.
*   **Placentation:** **Dichorionic diamniotic (DCDA)**. The placentas may be completely separate or secondarily fused.
*   **Incidence:** Accounts for approximately **25–30%** of all monozygotic twins.

#### 2. Duplication of Inner Cell Mass (Days 4–8)
*   **Mechanism:** The embryo develops normally to the morula stage. During blastocyst formation, the inner cell mass (embryoblast) splits into two separate masses within a single trophoblast layer.
*   **Result:** The fetuses share a common [[chorion]] (and [[placenta]]) but develop in independent amniotic cavities.
*   **Placentation:** **Monochorionic diamniotic (MCDA)**.
*   **Incidence:** The most common form, accounting for **70–75%** of monozygotic twins.

#### 3. Duplication of the Embryonic Disc (Days 8–12)
*   **Mechanism:** Separation takes place after the amniotic sac has already begun to form. Two separate embryonic axes (each with its own primitive streak) are established within a single embryonic disc.
*   **Result:** Both fetuses share a single chorionic sac and a single amniotic sac.
*   **Placentation:** **Monochorionic monoamniotic (MCMA)**. 
*   **Incidence:** Rare, accounting for **1–2%** of monozygotic twins.

#### 4. Incomplete Duplication (After Day 12)
*   **Mechanism:** Separation of the embryonic disc occurs very late and remains incomplete.
*   **Result:** Formation of **[[conjoined twins]]** (Siamese twins).

> **Mnemonic for Timing of Monozygotic Splits:**
> **"DiDi, MoDi, MoMo, Conjoined"** -> **3, 8, 12**
> *   0–**3** Days: **Di**chorionic **Di**amniotic
> *   4–**8** Days: **Mo**nochorionic **Di**amniotic
> *   9–**12** Days: **Mo**nochorionic **Mo**noamniotic
> *   > **12** Days: **Conjoined**

### Hazards and Complications of Monochorionic Twinning
Monochorionic twins share a single placenta, which predisposes them to significant vascular and developmental complications.

#### Conjoined Twins (Double Monsters)
Incomplete separation of the embryonic disc results in twins joined at specific anatomical regions. Types include:
*   **Craniopagus**: United at the head.
*   **Thoracopagus**: United at the thorax (most common).
*   **Pygopagus**: United at the sacral/gluteal region.
*   **Cephalothoracopagus**: United at both the head and thorax.

#### Acephalic Acardiac Fetus
*   Due to an unequal division of the embryonic axis or vastly unequal blood supply.
*   The underdeveloped twin (the acardiac fetus) lacks a functioning heart and head, acting as a parasite dependent on the structurally normal twin (pump twin) for blood supply.

#### Parasitic Twins
*   Cessation of development of one embryo results in a severely malformed fetus.
*   This underdeveloped mass either attaches to the outside of the viable twin or becomes embedded internally within its body.

#### Vascular Anastomoses
*   Vascular shunts (artery-artery, artery-vein, or vein-vein) within the shared placenta can divert blood from one twin to another. 
*   This unbalanced flow can lead to severe conditions like Twin-Twin Transfusion Syndrome (TTTS).

### Comparison: Monozygotic vs. Dizygotic Twins

| Feature | Monozygotic twins (Identical) | [[Dizygotic twins]] (Fraternal) |
| :--- | :--- | :--- |
| **Origin** | Fertilization of a single ovum | Fertilization of two separate ova |
| **Incidence** | Less common (approx. 1/3 of twins) | More common (approx. 2/3 of twins) |
| **Genetic Constitution**| Exactly identical | Genetically dissimilar (like any siblings) |
| **Sex** | Always the same sex | May be the same or different sexes |
| **Physical Appearance** | Identical | Unlike/Fraternal |
| **Placentation/Membranes**| Can be DCDA, MCDA, or MCMA depending on split time | Always Dichorionic Diamniotic (DCDA) |

---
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
