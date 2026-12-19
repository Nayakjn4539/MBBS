---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 341
---

# Transplacental Infections

### Transplacental Infections in Infancy

Transplacental infections occur when a pathogen crosses the placental barrier from an infected mother to the developing [[Human Chorionic Gonadotropin|fetus]] during pregnancy. These intrauterine infections can lead to severe [[congenital anomalies]], [[Congenital Toxoplasmosis|fetal death]], or profound systemic illness in the neonate. 

The classic group of microorganisms responsible for these infections is collectively referred to as the TORCH complex.

**Mnemonic for TORCH Infections: "TORCHES"**
*   **T** - [[Toxoplasmosis]]
*   **O** - Others (e.g., [[Parvovirus infection|Parvovirus B19]], [[Zika virus]], [[HIV  AIDS|HIV]])
*   **R** - [[Rubella]]
*   **C** - [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV)
*   **H** - [[Herpes simplex virus]] (HSV)
*   **E** - [[Enteroviruses]]
*   **S** - [[Syphilis]]

> [!warning] Diagram Alert
> Flowchart demonstrating the pathways of vertical transmission (transplacental, intrapartum passage through the birth canal, and post-partum via breast milk) mapping to specific infectious agents.

#### Specific Pathogens and Pathologic Lesions

##### 1. Toxoplasmosis
Caused by the intracellular protozoan [[Toxoplasma gondii]], maternal infection can be transmitted to the fetus.
*   **Pathologic consequences:** Infection can result in fetal death and abortion.
*   **Neonatal manifestations:** Surviving infants typically present with neurological and ocular manifestations, including [[hydrocephalus]], microcephaly, cerebral calcifications, profound neurocognitive deficits, and chorioretinitis. 

##### 2. [[Congenital Syphilis]]
Vertical transmission of [[Treponema pallidum]] (the spirochete causing syphilis) occurs when the mother is suffering from primary or secondary syphilis.
*   **Late (Tardive) Syphilis features:** The hallmark of late congenital infection is a cluster of findings known as Hutchinson’s triad. 
*   **Mnemonic for [[Keratitis#Hutchinson's Triad|Hutchinson's Triad]]: "Ear, Eye, and Ivory"**
    1.  **Ear:** [[Sensorineural deafness]] (Eighth-nerve deafness).
    2.  **Eye:** [[Interstitial keratitis]].
    3.  **Ivory (Teeth):** Deformed Hutchinson’s teeth (small, peg-shaped, or screwdriver-shaped incisors).
*   **Associated finding:** Saddle-nose deformity due to destruction of the nasal bridge.

##### 3. [[Congenital Rubella]]
[[Rubella virus]] infection during early pregnancy produces a classic syndrome of multisystem anomalies.
*   **Clinical Features:** Hallmarks of [[congenital rubella syndrome]] include ocular defects (such as cataracts), cardiac defects, central nervous system manifestations, sensorineural deafness, [[Drug Induced Thrombocytopenia\|thrombocytopenia]], and [[Chronic Liver Disease|hepatosplenomegaly]].

##### 4. Herpes Simplex Virus (HSV)
While traditionally grouped under transplacental, Herpesvirus (usually HSV-2) is more commonly transmitted to the neonate during passage through the infected birth canal.
*   **Pathology:** Though infection may occasionally be mild, it frequently takes a fulminating course characterized by generalized lymphadenopathy and splenomegaly.
*   **Visceral Involvement:** Extensive necrotic foci are disseminated throughout the [[Anantomical development of lungs|lungs]], liver, [[Adrenal Glands - Anatomy and Physiology|adrenal glands]], and [[central nervous system]].

##### 5. Parvovirus B19
Parvovirus B19 is rapidly emerging as a leading infectious cause of nonimmune hydrops fetalis.
*   **Pathogenesis:** The virus exhibits a strong tropism for erythroid precursors (normoblasts) in the bone marrow. 
*   **Cellular effects:** Viral replication leads to [[apoptosis]] of these red cell progenitors, precipitating isolated red cell aplasia and subsequent profound fetal anemia and hydrops.
*   **Microscopic feature:** Characteristic intranuclear inclusions are visible within circulating and marrow erythroid precursors.

##### 6. Emerging and Other Notable Threats: Zika Virus and HIV
*   **Zika Virus:** Transmitted perinatally and via mosquito vectors, this [[Dengue|Flavivirus]] is profoundly teratogenic. In recent outbreaks, transplacental transmission was definitively linked to a marked increase in microcephaly in infected infants.
*   **[[Human Immunodeficiency Virus]] (HIV):** Perinatal transmission occurs transplacentally during pregnancy or in the immediate post-partum period. Severe defects in cell-mediated immunity follow if unchecked. 

---

#### Summary of Major Transplacental Pathogens and Clinical Findings

| Pathogen | Key Neonatal Manifestations and Pathologic Features |
| :--- | :--- |
| **Toxoplasma gondii** | Hydrocephalus, cerebral calcifications, chorioretinitis, microcephaly |
| **Treponema pallidum** | Hutchinson's triad (interstitial keratitis, [[Sensorineural Deafness\|deafness]], peg-teeth), saddle-nose deformity |
| **Rubella virus** | Ocular defects, cardiac defects, hepatosplenomegaly, thrombocytopenia |
| **Parvovirus B19** | Nonimmune hydrops fetalis, isolated red cell aplasia, intranuclear inclusions in normoblasts |
| **Herpes simplex virus** | Fulminating infection, necrotic foci in visceral organs (liver, lungs, CNS), lymphadenopathy |
| **Zika virus** | Marked microcephaly |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
