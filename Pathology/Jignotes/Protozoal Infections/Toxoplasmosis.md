---
status: pending
tags: []
subject: Pathology
topic: Protozoal Infections
up: 307
---

# Toxoplasmosis

### Etiology and Epidemiology
Toxoplasmosis is a highly prevalent infectious disease caused by the ubiquitous protozoan parasite, [[Toxoplasma gondii]]. Millions of individuals worldwide carry the parasite asymptomatically due to effective control by the host's immune system. In the United States, an estimated 11% of the population aged 6 years and older has been infected, whereas the prevalence reaches up to 95% in certain regions of the world. 

### Transmission Pathways
Infection in humans can occur through several distinct routes:
*   **Foodborne:** Ingestion of undercooked meats (such as pork, lamb, and venison) that are contaminated with tissue cysts.
*   **Environmental:** Ingestion of oocysts via drinking contaminated water, or accidental ingestion after handling contaminated soil or cleaning a cat litter box.
*   **Vertical:** Transplacental transmission during pregnancy leading to [[congenital toxoplasmosis]].
*   **Iatrogenic:** Rarely, infection can be acquired through a [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] or [[organ transplantation]].

> [!warning] Diagram Alert
> Life cycle and transmission pathways of Toxoplasma gondii including feline definitive hosts and human intermediate hosts

### Clinical Manifestations
The clinical presentation of toxoplasmosis varies significantly based on the patient's age and immune status.

#### 1. Immunocompetent Hosts
*   The vast majority of infections are asymptomatic. 
*   Approximately 10% to 20% of patients experience a benign, self-limited illness lasting weeks to months.
*   Symptoms often mimic [[infectious mononucleosis]], presenting with lymphadenopathy (swollen lymph nodes) and myalgias (muscle aches).
*   Laboratory findings may reveal an absolute lymphocytosis with the presence of atypical lymphocytes.
*   After the acute phase, the organism establishes a latent infection.

#### 2. Immunocompromised Hosts (e.g., [[AIDS]] or Transplant Patients)
*   Significant and life-threatening disease occurs, typically due to the reactivation of a latent infection.
*   **[[Central Nervous System]] (CNS):** [[Toxoplasma encephalitis]] is the most common opportunistic pathogen of the CNS in patients with AIDS. It is a major cause of CNS disease, seen in approximately 15% of these patients.
*   **Other Organs:** Severe manifestations can also include [[myocarditis]] and pneumonitis.

#### 3. Congenital Toxoplasmosis
*   Results from maternal infection during pregnancy, though symptoms may not become evident for months or even many years after birth.
*   Severe cases can lead to fetal death or [[abortion]].
*   Survivors may present with severe neurologic and ocular sequelae, including [[hydrocephalus]], microcephaly, cerebral calcifications, and neurocognitive deficits.
*   **Ocular Involvement:** Congenital chorioretinitis is characteristically bilateral, which contrasts with acquired [[ocular toxoplasmosis]] that is typically unilateral.
*   Prompt treatment at birth may reduce the ultimate severity of these sequelae.

**Mnemonic for Congenital Toxoplasmosis Sequelae:**
*Remember:* **C**ats **H**ide **I**n **M**y **C**loset
*   **C**horioretinitis
*   **H**ydrocephalus
*   **I**ntracranial calcifications (cerebral calcifications)
*   **M**icrocephaly
*   **C**ognitive deficits

### Morphology and Histopathology
The histopathological evaluation reveals distinct parasitic forms and tissue reactions depending on the chronicity and location of the infection.

*   **Tissue Cysts:** The parasites form cysts predominantly in skeletal muscle, myocardium, visceral organs, the brain, and the eyes. 
*   **Cyst Characteristics:** Cysts range from 5 to 100 µm in size and possess a thin wall. Inside, they contain crescent-shaped bradyzoites that measure approximately 1.5 µm by 7 µm. 
*   **Inflammatory Response:** Intact cysts can remain in the host for a lifetime without inciting any surrounding [[inflammation]]. 
*   **Active Infection Forms:** Tachyzoites (the rapidly dividing form) can be observed in stained fluid specimens, such as bronchoalveolar lavage fluid, especially in immunocompromised hosts.

> [!warning] Diagram Alert
> Histological appearance of Toxoplasma gondii tissue cyst containing bradyzoites in a brain biopsy

### Laboratory Diagnosis

| Diagnostic Modality | Key Findings and Utility |
| :--- | :--- |
| **Serologic testing** | The most common method of diagnosis; detects specific anti-Toxoplasma antibodies. |
| **[[Molecular Diagnostics\|Polymerase chain reaction]] (PCR)** | Highly sensitive assay performed on blood or [[cerebrospinal fluid]] (CSF); allows for a rapid and less invasive diagnostic approach. |
| **Tissue biopsy and Cytology** | Direct observation of cysts or tachyzoites in tissues or fluids. |
| **Special Stains** | Organisms can be visualized using the periodic acid-Schiff stain (PAS), Giemsa stain, or routine hematoxylin and eosin stain (H&E). |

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
