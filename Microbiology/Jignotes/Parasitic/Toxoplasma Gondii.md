---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 284
---

# Toxoplasma Gondii

## General Characteristics & Classification
*   **Classification**: Toxoplasma gondii is an obligate intracellular coccidian parasite belonging to the phylum Sporozoa (Apicomplexa).
*   **Etymology**: Derived from the Greek word *"Toxon"* (meaning arc or bow), referring to the characteristic curved shape of the tachyzoites.
*   **Hosts**:
    *   **Definitive host**: Cat and other felines (where sexual reproduction occurs, leading to oocyst formation).
    *   **Intermediate host**: Man and a wide range of domestic and wild vertebrates (where asexual reproduction occurs).

> [!warning] Diagram Alert
> life cycle of toxoplasma gondii showing definitive host cat and intermediate host man with respective reproductive stages

## Morphological Forms
Toxoplasma gondii exists in three distinct morphological stages during its life cycle:

| Morphological Form | Characteristics | Clinical Significance |
| :--- | :--- | :--- |
| **Tachyzoite** | Crescent, comma, or bow-shaped. Multiplies rapidly via endodyogeny. | Found in acute infection. Invades [[macrophages]] and reticuloendothelial cells, directly destroying host tissues. |
| **Bradyzoite** | Slowly multiplying form contained within a tissue cyst. | Responsible for latent/chronic infection. Resides mainly in skeletal muscle, cardiac muscle, and brain. |
| **Oocyst** | Oval structure containing sporozoites after sporulation. | The sexual form produced only in the intestines of felines and excreted in cat feces. |

## Modes of Transmission
Humans acquire the infection through multiple routes. 

*Mnemonic for Transmission: **C-M-B-T***
*   **C** - **Cat feces**: Ingestion of sporulated oocysts from contaminated soil, water, or cat litter boxes.
*   **M** - **Meat**: Ingestion of undercooked or raw meat containing tissue cysts (bradyzoites).
*   **B** - **[[Blood]]**: Through contaminated blood transfusions or needle-stick injuries.
*   **T** - **Transplacental transmission**: From an acutely infected mother to the fetus (vertical transmission). Organ **Transplantation** is also a risk.

## Pathogenesis and Clinical Features
Infection outcomes vary significantly based on the host's immune status. 

### 1. Immunocompetent Hosts
*   Most infections are completely asymptomatic.
*   When symptomatic, it mimics [[infectious mononucleosis]], presenting with mild fever, myalgia, and cervical lymphadenopathy.
*   Parasites eventually encyst in tissues, entering a dormant state.

### 2. Immunocompromised Hosts (e.g., AIDS Patients)
*   Typically occurs due to reactivation of a latent tissue cyst when the CD4+ T cell count drops below 100/µL.
*   **[[Toxoplasma encephalitis]] (TE)**: The most common and lethal manifestation. The parasite invades the [[central nervous system]], causing focal necrosis and necrotizing encephalitis.
*   **Clinical Presentation**: Altered mental status, seizures, focal neurologic deficits (cranial nerve palsies, visual-field loss), and cerebellar signs.
*   **Disseminated toxoplasmosis**: Can also involve the myocardium, lungs (pneumonitis), and colon.

### 3. Congenital Toxoplasmosis
*   Occurs when a pregnant woman acquires a primary infection during pregnancy.
*   Transmission in the *first trimester* results in more severe fetal damage (stillbirths or major anomalies).
*   **Classic Triad (Mnemonic: HCC)**:
    *   **H** - **[[Hydrocephalus]]**
    *   **C** - **Cerebral calcifications** (brain lesions)
    *   **C** - **Chorioretinitis** (a major cause of blindness in newborns)

## Laboratory Diagnosis

### 1. Direct Microscopy
*   **Specimens**: [[Cerebrospinal fluid]] (CSF), peripheral blood, bone marrow aspirate, bronchoalveolar lavage, or tissue biopsy.
*   **Staining**: 
    *   Giemsa stain or Periodic acid-Schiff (PAS) stains reveal characteristic comma-shaped tachyzoites inside macrophages.
    *   Histopathology of brain/muscle biopsies can demonstrate pseudocysts or tissue cysts containing bradyzoites.

### 2. Serology (Antibody Detection)
*   **Sabin-Feldman dye test**: The gold standard for detecting anti-Toxoplasma antibodies (primarily IgG).
*   **[[Enzyme-linked immunosorbent assay]] (ELISA)**: Detects specific IgM (acute infection) and IgG (past exposure).
*   **IgA avidity test**: Helps differentiate between a recent (acute) and a past (chronic) infection.

### 3. Molecular Methods
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR)**: Highly sensitive and specific. Used to detect Toxoplasma-specific DNA in CSF, blood, or [[amniotic fluid]] (vital for diagnosing [[congenital toxoplasmosis]]).

### 4. Imaging
*   **[[Computed Tomographyscan|Computed tomography]] (CT)** and **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI)** of the brain are essential in diagnosing Toxoplasma encephalitis.
*   Typically reveals multiple ring-enhancing space-occupying lesions, mostly localized in the [[basal ganglia]], brainstem, and corticomedullary junction.

### 5. Animal Inoculation
*   Intraperitoneal inoculation of clinical samples into healthy mice. Tachyzoites can be recovered from the peritoneal fluid 7-10 days later.

## Treatment and Management
Antiparasitic therapy targets the actively replicating tachyzoites but does not eradicate the encysted bradyzoites.

*   **Drug of Choice**: A combination of **[[Pyrimethamine]]** and **[[Sulfadiazine]]**. 
*   **Folinic Acid (Leucovorin)** is co-administered to prevent bone marrow suppression caused by Pyrimethamine.
*   **Pregnancy**: **[[Spiramycin]]** is the drug of choice for pregnant women to prevent transplacental transmission (it concentrates in the placenta).
*   **AIDS Patients**: Require life-long **secondary prophylaxis** (maintenance therapy) with Pyrimethamine + Sulfadiazine to prevent relapse of Toxoplasma encephalitis.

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
