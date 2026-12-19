---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 241
---

# Congenital Toxoplasmosis

### Etiology and Transmission
Congenital toxoplasmosis is caused by the transplacental transmission of [[Toxoplasma gondii]], an obligate intracellular protozoan parasite. 
*   **Hosts:** Feline animals (cats) act as the definitive hosts and shed millions of infectious oocysts in their feces. Humans and other animals act as intermediate hosts, where the parasite lies dormant as bradyzoites within tissue cysts.
*   **Maternal Infection:** Mothers typically acquire the infection through the feco-oral route by ingesting oocysts from unwashed fruits and vegetables, contaminated water, or cat feces, or by consuming raw/undercooked meat containing tissue cysts or unpasteurized goat milk. 
*   **Gestational Timing and Risk:**
    *   *First Trimester:* The risk of transmission is lowest, but if it occurs, the fetal damage is devastating, leading to severe malformations, hydrops fetalis, or perinatal death.
    *   *Third Trimester:* The risk of transmission is highest (approximately 65%), but the resulting fetal infection is usually mild or entirely asymptomatic at birth.

> [!warning] Diagram Alert
> life cycle of Toxoplasma gondii showing definitive feline hosts, intermediate hosts, and routes of transmission to humans and the fetus

### Clinical Manifestations
Most infected newborns are asymptomatic at birth but can develop manifestations later in life, particularly involving the central nervous system and eyes.

**The Classic Triad**
The pathognomonic clinical triad of congenital toxoplasmosis includes:
1.  **Chorioretinitis:** Often involves the macula, presenting with heavily pigmented chorioretinal scars, visual impairment, [[strabismus]], [[nystagmus]], and [[optic atrophy]].
2.  **[[Hydrocephalus]]:** Associated with ventriculomegaly or macrocephaly.
3.  **Diffuse cerebral calcifications:** Characteristically diffuse or scattered throughout the brain parenchyma (in contrast to the periventricular calcifications seen in congenital cytomegalovirus infection).

**Other Systemic and Neurological Signs**
*   **CNS:** Microcephaly, mental retardation, developmental delay, and [[seizures]].
*   **Systemic:** Intrauterine growth retardation (IUGR), prematurity, [[Chronic Liver Disease|hepatosplenomegaly]], prolonged [[neonatal jaundice]], petechiae, and [[Hemorrhagic Disorders|purpura]].

*Mnemonic for the Classic Triad of Toxoplasmosis:* **C**ats **H**ave **C**laws
*   **C**horioretinitis
*   **H**ydrocephalus
*   **C**alcifications (Diffuse)

### Diagnosis
Because maternal and neonatal serology can yield false positives, careful diagnostic confirmation is required. 
*   **Serological Testing:** Detection of specific IgM antibody in neonatal cord blood confirms congenital infection. If maternal IgG antibody is passively transferred, a persistent IgG antibody positivity at 12 months of age with negative IgM suggests an infection older than one year. Other serological assays include the Sabin-Feldman dye test, Double sandwich ELISA, and indirect fluorescent antibody tests.
*   **Molecular Testing:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) from amniotic fluid, [[cerebrospinal fluid]] (CSF), or neonatal blood is highly specific and is the preferred confirmatory test.
*   **Cultures:** The parasite can be isolated from body fluids or tissue biopsy specimens through inoculation into mice or tissue cultures.
*   **Neuroimaging:** Ultrasound or CT scan of the brain is essential to evaluate for diffuse cerebral calcifications and hydrocephalus.

### Management and Prevention
**Treatment of the Neonate**
All congenitally infected infants require treatment for 12 months to prevent further neurological and ocular damage. 
*   **Triple Drug Therapy:** The standard regimen consists of [[pyrimethamine]] (e.g., 1.25 mg/kg), [[sulfadoxine]] or [[sulfadiazine]] (e.g., 25 mg/kg), and folinic acid (e.g., 50 mg/kg) given every week. 
*   **Toxicity Management:** Pyrimethamine is an antifolate that can cause severe bone marrow suppression, leading to [[Drug Induced Thrombocytopenia|thrombocytopenia]] and [[leukopenia]]. Folinic acid is co-administered strictly to counteract these hematological side effects, and weekly blood counts are required.
*   **Corticosteroids:** Systemic [[prednisolone]] (20–40 mg) is added to the regimen if the infant has vision-threatening chorioretinitis or significantly elevated CSF protein.

**Prenatal Management and Prevention**
*   Acutely infected pregnant women are treated with [[spiramycin]] to prevent transplacental passage of the parasite to the fetus.
*   If a severe infection is diagnosed at <16 weeks of pregnancy, options for medical termination of pregnancy may be discussed with the parents.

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
