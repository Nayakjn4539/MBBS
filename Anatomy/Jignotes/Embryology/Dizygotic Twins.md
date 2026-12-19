---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 189
---

# Dizygotic Twins

Dizygotic twins, commonly referred to as fraternal twins, represent the most frequent form of twinning in human reproduction. They occur when two separate ova are shed simultaneously from the [[ovary]] and are subsequently fertilized by two independent spermatozoa. 

#### Pathogenesis and Genetics
Unlike [[monozygotic twins]], which arise from a single fertilized ovum, dizygotic twins develop from two completely distinct zygotes. 
*   **Genetic Constitution:** Because they originate from separate gametes, dizygotic twins possess independent genetic constitutions and are genetically dissimilar. 
*   **Phenotypic Appearance:** They do not resemble each other any more than typical siblings born of the same parents at different times. 
*   **Sex:** They may be of the same sex or of completely different sexes.

#### Incidence and Risk Factors
Dizygotic twinning is significantly more common in human beings than monozygotic twinning. 
*   **Ovulation Factors:** The condition strictly results from multiple ovulations.
*   **Medical Interventions:** The incidence of dizygotic twins (and higher-order multiple births like triplets or quadruplets) is noticeably increased in patients undergoing treatments for infertility. The administration of gonadotrophins or other ovulation-stimulating drugs strongly predisposes women to release multiple ova in a single cycle.

#### Fetal Membranes and Placentation
The arrangement of the fetal membranes in dizygotic twins is strictly dependent on the fact that two separate blastocysts implant into the uterine endometrium. 
*   **Amnion and Chorion:** Each fetus develops within its own independent amniotic sac and chorionic sac. Therefore, dizygotic pregnancies are always **dichorionic** and **diamniotic**. 
*   **Placental Fusion vs. Separation:** 
    *   **Separated:** If the two blastocysts implant widely apart, they will develop completely separate placentae and chorionic sacs.
    *   **Fused:** If the implantation sites are in close proximity, the expanding placental tissues and chorionic membranes may abut and fuse. 
*   **Structure of Fused Placentae:** When the placentae fuse, the separating partition between the two fetal cavities remains thick. It is composed of exactly four membranes: two amnia and two choria. Furthermore, a ridge of firmer tissue develops at the base of these dividing membranes where the two expanding placental masses physically push against each other.

> [!warning] Diagram Alert
> the formation of dizygotic twins from two separate ova and spermatozoa showing both separate and fused dichorionic diamniotic placentae and the four-layer separating membrane

#### Clinical Comparison: Monozygotic vs. Dizygotic Twins

| Feature | Monozygotic Twins | Dizygotic Twins |
| :--- | :--- | :--- |
| **Number of ova fertilized** | Fertilization of a single ovum | Fertilization of two separate ova |
| **Incidence** | Less frequent | Most frequent form of twinning |
| **Sex of embryos/fetuses** | Always similar sex | Same or different sexes |
| **Appearance** | Identical in every way | Unlike / fraternal twins |
| **Genetic constitution** | Identical genetic constitution | Genetically dissimilar |
| **Number of [[Amnion]], [[Chorion]], [[Placenta]]** | Variable (mostly diamniotic, monochorionic) | Always two amnia, two choria, and two placentae (bichorial, biamniotic) |

> **Mnemonic for Dizygotic Twins:**
> Think of the **"4 D's"** of **D**izygotic Twins:
> **D**ifferent eggs & sperms
> **D**ifferent genes
> **D**ichorionic 
> **D**iamniotic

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
