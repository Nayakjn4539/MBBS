---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 244
---

# Perinatal HSV

### Etiology and Pathogenesis
Perinatal [[Herpes Simplex Virus]] (HSV) infection is a critical component of the ToRCH infections (Toxoplasmosis, Rubella, Cytomegalovirus, and Herpes simplex virus) affecting the newborn. The condition is most commonly caused by Herpes simplex virus type 2 (HSV-2) acquired during transit through an infected maternal genital tract, leading to a severe disseminated herpes infection. However, Herpes simplex virus type 1 (HSV-1) is increasingly recognized, accounting for approximately one-third of neonatal herpetic conjunctivitis cases. 

> [!warning] Diagram Alert
> Flowchart detailing the transmission pathways of Perinatal HSV and subsequent clinical categorization into SEM, CNS, and Disseminated disease

### Clinical Manifestations
Neonatal HSV typically presents between 1 and 2 weeks after birth. The clinical presentation is broadly classified into three overlapping categories:

*Mnemonic to remember Neonatal HSV categories: **S-C-D***
*   **S**EM (Skin, Eyes, Mouth)
*   **C**NS (Central Nervous System)
*   **D**isseminated

#### 1. Skin, Eyes, and Mouth (SEM) Disease
*   **Skin:** Presents with characteristic vesicles or pustules on an erythematous base.
*   **Eyes:** Neonatal herpetic conjunctivitis typically manifests with a watery discharge and conjunctival injection.
*   **Mouth:** Herpetic gingivostomatitis can occur, producing painful ulceration of the buccal mucosa, tongue, and lips, which may impair swallowing and lead to poor feeding. 

#### 2. Central Nervous System (CNS) Disease
*   Infection of the brain can result in acute necrotising encephalitis.
*   Manifestations include lethargy, irritability, temperature instability, and a flurry of brief tonic-clonic [[seizures]].
*   Progressive disease may lead to a comatose state and irreversible brain damage if not promptly managed.

#### 3. Disseminated Disease
*   Presents as an overwhelming septicaemic illness involving multiple visceral organs.
*   **Hepatic involvement:** Manifests as hepatitis with early-onset [[jaundice]].
*   **Hematological involvement:** Manifests as severe [[Drug Induced Thrombocytopenia|thrombocytopenia]] leading to petechiae and [[Hemorrhagic Disorders|purpura]].
*   Carries a remarkably high mortality rate and a grave prognosis.

### Diagnosis and Investigations
Prompt diagnosis requires a high index of suspicion, especially when maternal [[genital herpes]] or cold sores are noted. 

| Investigation | Findings / Rationale |
| :--- | :--- |
| **Viral Culture & [[Molecular Diagnostics\|Polymerase chain reaction]] (PCR)** | PCR testing of the [[cerebrospinal fluid]] (CSF) is the gold standard for confirming Herpes simplex encephalitis. Conjunctival scrapings are utilized for PCR and viral culture in cases of ocular involvement. |
| **Cerebrospinal fluid (CSF) Analysis** | Typically shows mild pleocytosis (predominantly lymphocytes) and an increase in CSF protein with normal glucose levels. |
| **Ocular Fluorescein staining** | Essential for assessing herpetic eye disease; typically reveals punctate keratitis or classic dendritic ulceration of the cornea. |
| **[[Electroencephalogram]] (EEG)** | May demonstrate diffuse slowing or Periodic lateralised epileptiform discharges (PLEDS), highly suggestive of HSV encephalitis. |
| **Neuroimaging** | [[Magnetic Resonance Imaging#Magnetic Resonance Imaging\|Magnetic resonance imaging]] (MRI) or [[Computed Tomographyscan\|Computed tomography]] (CT) may show characteristic focal ischemic changes, edema, or necrosis, particularly involving the temporal lobes. |

### Management 
Neonatal HSV is a medical emergency requiring aggressive antiviral therapy to prevent severe morbidity and mortality. 

#### Systemic Antiviral Therapy
Intravenous [[Acyclovir|Aciclovir]] is the definitive treatment of choice, and dosing is strictly determined by the neonate's post-conceptional age.
*   **For Neonates < 35 weeks post-conceptional age:** Administer 40 mg/kg/day IV divided every 12 hours for 14 to 21 days.
*   **For Neonates ≥ 35 weeks post-conceptional age:** Administer 60 mg/kg/day IV divided every 8 hours for 14 to 21 days.

#### Ophthalmic Management
*   Prompt ophthalmological review is required.
*   **Topical Therapy:** Apply Aciclovir 3% eye ointment instilled 5 times a day.
*   **Systemic Therapy:** Systemic Aciclovir is strongly advised for recurrent [[viral keratitis]] or when there is concurrent systemic involvement.
*   **Complication Management:** Steroid eye drops may be cautiously used alongside antivirals under specialist guidance to manage subsequent inflammation, preventing complications such as [[cataract]] and [[glaucoma]].

### Complications & Prognosis
*   Despite aggressive therapy, disseminated disease and HSV encephalitis carry a high risk for mortality and long-term neurodevelopmental impairment (e.g., [[cerebral palsy]], mental retardation, or [[epilepsy]]).
*   Untreated or recurrent ocular infections may cause insidious loss of vision due to corneal scarring, [[optic atrophy]], or anterior chamber debris.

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
