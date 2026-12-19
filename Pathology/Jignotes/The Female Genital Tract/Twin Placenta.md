---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 828
---

# Twin Placenta

*(Note: Detailed classifications and twin-specific complications of twin placentation provided below extend beyond the given sources and you may want to independently verify this information, as the provided texts note twin placenta only briefly as a placental abnormality.)*

#### Normal Placental Background
To properly evaluate a Twin Placenta, one must first understand the architecture of the normal, singleton [[Placenta Functions|Placenta]].
*   **Gross Appearance:** A normal, full-term Placenta is a blue-red, flattened, discoid organ measuring 15-20 cm in diameter and 2-4 cm in thickness. It weighs approximately 400-600 gm, representing about one-sixth the weight of a newborn.
*   **Structure:** It is a unique organ derived from both maternal tissues (forming cotyledons from the Decidua Basalis) and foetal tissues (forming functional Chorionic Villi). 
*   **Umbilical Cord:** Contains two Umbilical Arteries and one Umbilical Vein that attach at the foetal surface.

#### Pathology of Twin Placentation
In pathology, the Twin Placenta is classified as a significant condition under the broader category of Placental Abnormalities, grouped alongside other major pathological entities like Placenta Accreta and Placenta Praevia. Gross and microscopic examination of the Twin Placenta after birth is critical for determining Zygosity and understanding the etiology of potential foetal complications.

> [!warning] Diagram Alert
> Illustration of DCDA, MCDA, and MCMA twin placentas highlighting the thickness of the separating membranes (chorion and amnion) and shared versus separate vascular beds

#### Types of Twin Placentas
Placentation in twins is determined by two major factors: **Zygosity** (number of fertilized ova) and **Timing of Cleavage** (when the zygote splits).

**1. Dizygotic Twins (Fraternal)**
*   Arise from two separate ova fertilized by two separate sperms.
*   **Always** result in a **Dichorionic Diamniotic Placenta (DCDA)**.
*   The placentas may be completely separate or physically fused if they implant close together, but their respective circulations remain entirely separate.

**2. Monozygotic Twins (Identical)**
*   Arise from a single fertilized ovum that splits.
*   The type of placenta and amniotic sacs depends entirely on the *timing of zygote cleavage*:

| Time of Cleavage | Chorionicity & Amnionicity | Placental Characteristics |
| :--- | :--- | :--- |
| **0–4 Days** | **Dichorionic Diamniotic (DCDA)** | Two Chorions, two Amnions. Placentas may be fused or separate. Thick separating membrane. |
| **4–8 Days** | **Monochorionic Diamniotic (MCDA)** | One Chorion, two Amnions. Single shared placenta. Thin separating membrane. |
| **8–12 Days** | **Monochorionic Monoamniotic (MCMA)** | One Chorion, one Amnion. Single shared placenta with no separating membrane. High risk of cord entanglement. |
| **> 13 Days** | **Conjoined Twins** | Single placenta, single sac, incomplete physical separation of fetuses. |

> **Mnemonic for Monozygotic Cleavage Timing:**
> **D**i**D** **M**om **M**ake **C**offee?
> *   **D**i**D**i = Dichorionic Diamniotic (Days 0-4)
> *   **M**om = Monochorionic Diamniotic (Days 4-8)
> *   **M**ake = Monochorionic Monoamniotic (Days 8-12)
> *   **C**offee = Conjoined (Days 13+)

> [!warning] Diagram Alert
> Flowchart showing the timing of zygote cleavage in monozygotic twins and the resulting chorionicity and amnionicity

#### Pathological Examination of the Separating Membrane
The most critical part of examining a fused Twin Placenta is assessing the separating membrane (the "T-zone" where membranes meet the placental surface):
*   **Dichorionic (DCDA):** The dividing membrane consists of 4 layers (Amnion-Chorion-Chorion-Amnion). It is thick and opaque. Macroscopically, it forms a "Twin Peak" or "Lambda sign" at the placental junction.
*   **Monochorionic (MCDA):** The dividing membrane consists of only 2 layers (Amnion-Amnion). It is thin, translucent, and easily peels apart. Macroscopically, it forms a direct "T-sign" at the insertion point.

#### Complications Specific to Twin Placentas
Monochorionic placentas share a single vascular bed, leading to unique anastomoses (arterio-venous, arterio-arterial, and veno-venous). If these anastomoses are unbalanced, major complications arise:

1.  **Twin-Twin Transfusion Syndrome (TTTS):**
    *   Caused by deep, unbalanced arterio-venous (AV) anastomoses.
    *   **Donor Twin:** Hypovolemic, anemic, oliguric, growth-restricted (often appearing as a "stuck twin").
    *   **Recipient Twin:** Hypervolemic, polycythemic, polyuric, and at risk for high-output cardiac failure.
2.  **Twin Anemia Polycythemia Sequence (TAPS):**
    *   A slower, chronic form of TTTS caused by minuscule AV anastomoses.
    *   Presents with severe hemoglobin discordance but lacks the severe amniotic fluid volume discordance seen in classical TTTS.
3.  **Twin Reversed Arterial Perfusion Sequence (TRAP):**
    *   A rare, severe complication where a structurally normal "pump" twin pumps blood backwards through arterial-arterial anastomoses into a severely malformed "acardiac" twin (which lacks a functional heart and brain).
4.  **Velamentous Cord Insertion:**
    *   The [[The Umbilical Cord|Umbilical Cord]] inserts into the foetal membranes rather than the central placental disc. This is significantly more common in multiple gestations and increases the risk of vessel rupture (Vasa Praevia).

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
