---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 182
---
# Inoculation in Eggs

### Inoculation in Embryonated Eggs for Viral Cultivation

Virus isolation and cultivation require living cells, as viruses are obligate intracellular parasites and cannot grow on artificial cell-free media. Embryonated hen's eggs (typically 7 to 12 days old) are extensively used for this purpose. The specimens are inoculated into specific anatomical sites within the egg and then incubated for 2 to 9 days to allow viral replication.

> [!warning] Diagram Alert
> schematic cross-section of an embryonated hen's egg showing different routes of viral inoculation including chorioallantoic membrane, amniotic cavity, allantoic cavity, and yolk sac

#### Routes of Egg Inoculation

Depending on the tissue tropism of the targeted viral pathogen, different compartments of the embryonated egg are chosen for inoculation.

**1. Chorioallantoic Membrane (CAM) Route**
*   **Target Organisms:** [[Smallpox|Variola virus]], [[Poxviruses#Vaccinia Virus|Vaccinia virus]], and [[Herpes simplex virus]].
*   **Characteristics:** Inoculation on the CAM produces visible, characteristic localized lesions known as Pocks. 
*   **Clinical Utility:** The number of pocks produced on the CAM represents the approximate number of infective virus particles in the inoculum, a technique known as the Pock assay.

**2. Amniotic Sac Route**
*   **Target Organisms:** [[Influenza virus]] (types A, B, and C).
*   **Characteristics:** The virus multiplies within the [[amniotic fluid]] and the cells lining the amniotic cavity.
*   **Clinical Utility:** This is the preferred and most sensitive route for the primary isolation of the Influenza virus from clinical samples. Viral growth is typically measured by the detection of Hemagglutinin antigens directly in the aspirated amniotic fluid.

**3. Allantoic Cavity Route**
*   **Target Organisms:** Influenza A virus, Yellow fever virus (specifically the 17D vaccine strain).
*   **Characteristics:** The allantoic cavity provides a large volume of fluid, allowing for high-yield viral replication. Note that while the amniotic sac supports Influenza A, B, and C, the allantoic cavity *only* supports the growth of Influenza A virus.
*   **Clinical Utility:** Used primarily for bulk viral production, such as the mass manufacturing of the [[Influenza vaccine]] and the Yellow fever 17D vaccine. 

**4. Yolk Sac Route**
*   **Target Organisms:** 
    *   *Viruses:* [[Arboviruses]] (e.g., Japanese B encephalitis virus, Saint Louis encephalitis virus, [[Arboviruses#West Nile Virus|West Nile virus]]).
    *   *Bacteria (Obligate/Facultative Intracellular):* Rickettsia, [[Chlamydia Trachomatis|Chlamydia]], and [[Haemophilus ducreyi]].
*   **Characteristics:** Nutrient-rich environment that supports the growth of highly fastidious and intracellular agents.
*   **Clinical Utility:** Growth of the aforementioned Arboviruses and bacteria typically results in the rapid death of the chick embryo.

---

#### Summary Table: Routes of Egg Inoculation and Target Organisms

| Route of Inoculation | Target Organisms | Key Diagnostic/Clinical Use |
| :--- | :--- | :--- |
| **Chorioallantoic Membrane (CAM)** | Variola virus, Vaccinia virus, Herpes simplex virus | Morphological identification via Pocks; Quantification via Pock assay |
| **Amniotic Sac** | Influenza virus (Types A, B, and C) | Primary clinical isolation; Detection via Hemagglutinin antigens |
| **Allantoic Cavity** | Influenza A virus, Yellow fever virus | High-yield cultivation for vaccine production (e.g., Yellow fever 17D vaccine) |
| **Yolk Sac** | Arboviruses (e.g., Japanese B encephalitis virus), Rickettsia, Chlamydia, Haemophilus ducreyi | Cultivation of intracellular agents; often causes death of the embryo |

---

#### Mnemonic for Egg Inoculation Routes
To easily recall which organism goes into which part of the egg, remember: **"CAM Has Pox, Am I All In A Year? YARC!"**

*   **CAM Has Pox**: **CAM** = **H**erpes, **P**oxviruses (Variola/Vaccinia)
*   **Am I**: **Am**niotic = **I**nfluenza (All types for isolation)
*   **All In A Year**: **All**antoic = **In**fluenza **A**, **Y**ellow fever
*   **YARC**: **Y**olk sac = **A**rboviruses, **R**ickettsia, **C**hlamydia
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
