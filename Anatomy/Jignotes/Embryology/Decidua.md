---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 182
---

# Decidua

### Definition and Overview

The Decidua is the highly modified uterine endometrium (specifically the functional stratum) following the [[implantation]] of the [[blastocyst]]. The term literally translates to "falling off," which highlights its ultimate fate: it separates and is shed from the uterus during childbirth.

### The Decidual Reaction

Following implantation, the endometrium undergoes a profound morphological and biochemical transformation known as the decidual reaction. This process is primarily driven and maintained by high levels of maternal [[progesterone]] and human chorionic gonadotropin (hCG) (secreted by the syncytiotrophoblast).

**Key Histological and Cellular Changes:**

- **Stromal Cells:** Become significantly enlarged, rounded, and vacuolated. They store abundant amounts of [[glycogen]] and [[lipids]], formally becoming decidual cells.
- **Extracellular Matrix:** The intercellular substance increases, giving the tissue a highly edematous and vascular appearance.
- **Glands and Vessels:** The endometrial glands acquire an intensified, saw-toothed appearance, and the spiral arteries become highly tortuous and dilated.

**Functions of the Decidual Reaction:**

1.  Provides essential early nutrition (via stored glycogen and lipids) to the embryo before the [[placenta]] is fully established to take over this function.
2.  Acts as a defensive mechanism to protect the deeper layers of the endometrium and myometrium from uncontrolled invasion by the [[trophoblast]].

### Subdivisions of the Decidua

Based on its topographical relationship to the implanted embryo, the decidua is anatomically divided into three distinct regions:

> [!warning] Diagram Alert
> subdivisions of the decidua showing decidua basalis, capsularis, and parietalis in relation to the implanted embryo and uterine cavity

| Subdivision                | Alternate Name       | Anatomical Location & Features                                                                                              | Primary Function/Significance                                                                                   |
| :------------------------- | :------------------- | :-------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------- |
| **Decidua basalis**    | Decidua serotina | The portion lying deep to the implanted blastocyst at the embryonic pole. Contains large cells with high lipid content. | Firmly attaches to the [[chorion]] to form the maternal component of the placenta (the decidual plate). |
| **Decidua capsularis** | Decidua reflexa  | The superficial portion that overlies the embryo, surrounding it like a protective capsule.                             | Separates the developing conceptus from the main uterine lumen.                                         |
| **Decidua parietalis** | Decidua vera     | The remaining portion of the endometrium that lines the rest of the uterine cavity.                                 | Merges with the decidua capsularis as the pregnancy progresses.                                             |

\*Mnemonic to remember the subdivisions: **BCP\***

- **B**asalis is at the **B**ase (forms the placenta).
- **C**apsularis forms the **C**apsule (covers the embryo).
- **P**arietalis is on the **P**eriphery (lines the rest of the uterus).

### Fate of the Decidua

As the conceptus grows, the amniotic cavity and chorionic sac rapidly expand.

- **Obliteration of the Uterine Cavity:** The decidua capsularis stretches and bulges outward into the uterine cavity. By the end of the 3rd month of pregnancy, it gets pushed against and fuses with the decidua parietalis on the opposite wall, completely obliterating the uterine cavity.
- **Parturition:** At the end of a full-term pregnancy, the entire decidua is shed along with the placenta and fetal membranes.

### Radiological Anatomy: The Double Decidual Sac Sign

In early pregnancy ultrasonography (USG), the double decidual sac sign is an important marker of a normal intrauterine pregnancy. It is visualized as two concentric echogenic rings surrounding the gestational sac.

- **Inner Ring:** Represents the decidua capsularis.
- **Outer Ring:** Represents the decidua parietalis.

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
