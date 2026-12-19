---
status: pending
tags: []
subject: Obstetrics
topic: Multiple Pregnancy
up: 116
---

# Types and Etiology of Multiple Pregnancies

### Types of Multiple Pregnancies

Multiple pregnancy refers to the simultaneous development of more than one [[Human Chorionic Gonadotropin|fetus]] within the uterine cavity. They are primarily classified into two main types based on their zygosity and chorionicity.

#### 1. Dizygotic Twins (Fraternal or Non-identical)
*   Arise from the fertilization of two separate ova by two distinct spermatozoa during a single ovarian cycle.
*   They account for the majority of all twin pregnancies.
*   They are universally **dichorionic diamniotic** (DCDA), meaning each fetus has its own placenta, chorion, and amnion.
*   They can be of the same sex or different sexes and share only as much genetic material as regular siblings.

#### 2. Monozygotic Twins (Identical)
*   Arise from the fertilization of a single ovum by a single spermatozoon, followed by the division of the zygote into two equal halves.
*   They are genetically identical and always of the same sex.
*   The anatomical configuration of the placenta and fetal membranes strictly depends on the *timing of the division* of the fertilized ovum.

> [!warning] Diagram Alert
> flowchart showing the division of a single fertilized ovum at different days leading to dcda, mcda, mcma, and conjoined twins

*Timing of Division and Placentation:*
*   **Cleavage within 3 days (0-3 days):** Results in **Dichorionic diamniotic** (DCDA) twins. They have two placentas, two chorions, and two amnions.
*   **Cleavage between 4 to 8 days:** Results in **Monochorionic diamniotic** (MCDA) twins. They share a single placenta and one chorion but have two separate amniotic sacs. This is the **most common type** of monozygotic twinning.
*   **Cleavage between 8 to 14 days:** Results in **Monochorionic monoamniotic** (MCMA) twins. They share a single placenta, one chorion, and one amniotic sac.
*   **Cleavage after 14 days:** Results in **[[Conjoined twins]]**, where the fetuses are physically fused.

#### Anatomical Differences Among Twin Types

| Feature | Dichorionic Diamniotic (DCDA) | Monochorionic Diamniotic (MCDA) | Monochorionic Monoamniotic (MCMA) |
| :--- | :--- | :--- | :--- |
| **Number of Placentas** | 2 (can be fused or separate) | 1 (Single placenta) | 1 (Single placenta) |
| **Inter-twin Membrane Layers** | 4 layers (amnion-chorion-chorion-amnion) | 2 layers (amnion-amnion) | 0 layers (No dividing membrane) |
| **Thickness of Membrane** | Thick | Thin | Absent |
| **Placental Vascular Connections** | Rare / None | Present (Deep vascular connections) | Present (Superficial and deep vascular connections) |
| **Fetal Sex** | Same or different | Same | Same |

---

### Etiology and Risk Factors

The increasing incidence of multifetal pregnancies globally is heavily influenced by several maternal and iatrogenic factors.

To easily remember the key risk factors for multiple pregnancies, use this mnemonic: **FAMOUS**
*   **F**amily history
*   **A**RT (Assisted Reproductive Techniques)
*   **M**ultiparity and Maternal age
*   **O**vulation-inducing drugs
*   **U**nique populations (Race/Ethnicity variations)
*   **S**ize/Stature (Tall or heavy weight)

#### 1. Assisted Reproductive Techniques (ART)
*   The extensive use of in vitro fertilization (IVF) and embryo transfer is the most significant factor leading to the modern rise in multifetal pregnancies.
*   The artificial transfer of multiple embryos directly increases the rate of both dizygotic twins and higher-order multiples.

#### 2. Ovulation-Inducing Drugs
*   Medications used to treat infertility, such as gonadotrophins, stimulate the release of multiple ova in a single cycle.
*   A meticulous clinical history often reveals the recent use of these pharmacological agents in women presenting with twin pregnancies.

#### 3. Family History and Heredity
*   A strong family history of twinning significantly elevates the risk for multifetal gestation.
*   This genetic predisposition is most strongly expressed when the history is present on the **maternal side** of the family.

#### 4. Maternal Age and Parity
*   The frequency of multiple gestation naturally increases with advancing maternal age and with increasing parity (the number of previous pregnancies).
*   Older mothers naturally produce higher levels of endogenous [[follicle-stimulating hormone]] (FSH), increasing the likelihood of multiple follicular development and subsequent multiple ovulations.

#### 5. Race and Ethnicity
*   There is a marked variation in the incidence of multiple pregnancy among different populations.
*   It is highest among women of African descent, intermediate in Caucasians, and lowest in Asian populations.

#### 6. Maternal Stature and Nutrition
*   Taller and heavier women have a slightly elevated rate of twinning compared to shorter and thinner women.
*   An unusually high maternal weight gain in the early months of pregnancy, which is not explained by [[preeclampsia]] or obesity, is often an important clinical feature and clue indicating multiple gestation.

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
