---
status: pending
tags: []
subject: Dermatology
topic: Mycobacterial Infections
up: 69
---

# Lupus Vulgaris

Lupus vulgaris is a chronic, progressive, and highly destructive form of [[cutaneous tuberculosis]] caused by [[Mycobacterium tuberculosis]]. It occurs primarily in individuals who already possess a moderate to high degree of [[Cell Mediated Immunity]] against the tubercle bacillus. 

#### Pathogenesis and Transmission
*   **Source of Infection:** Can develop at sites of direct inoculation, within old [[scrofuloderma]] scars, or most frequently at distant sites from a primary infectious focus via hematogenous dissemination. 
*   **Immune Status:** Patients typically exhibit a robust immune response, characterized by a strongly positive tuberculin test (or [[Tuberculosis\|Mantoux test]]). 
*   **Bacterial Load:** The condition is heavily paucibacillary, meaning that actual tubercle bacilli are very sparse in the tissues and evolve very slowly over decades.
*   **Systemic Association:** Approximately 50% of affected patients have coexisting evidence of [[tuberculosis]] in other organ systems, mandating a complete systemic evaluation.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Lupus Vulgaris starting from hematogenous spread or exogenous inoculation in an individual with high immunity, leading to paucibacillary granuloma formation and progressive skin destruction

#### Clinical Features
*   **Sites of Predilection:** The face and buttocks are the most commonly afflicted anatomical regions.
*   **Morphology:** The initial lesion manifests as a soft, brownish-red papule or macule. 
*   **Plaque Formation:** Over time, these papules group and expand peripherally to form well-defined, annular plaques or arcuate plaques with an indurated margin. 
*   **Central Healing:** As the lesion expands centrifugally, the center heals, leaving behind a paper-thin, atrophic scar and marked depigmentation. 
*   **The Hallmark Sign:** The pathognomonic feature is the appearance of new lupomas (nodules) *within* the previously scarred and atrophic center. 
*   **Diascopy:** When firm pressure is applied to the border using a glass slide (diascopy or vitropression), the background erythema blanches to reveal pale, yellowish-brown or grey-green foci known classically as **apple jelly nodules**.

#### Clinical Variants
Depending on the tissue response, lupus vulgaris can manifest in distinct morphological forms:
1.  **Plaque form:** Flat plaques with a polycyclic or serpiginous configuration, leaving central scarring interspersed with active islands of disease.
2.  **Hypertrophic form:** Presents as soft tumorous growths or hyperkeratotic masses. Frequently complicated by tissue edema and lymphatic stasis (which can cause [[elephantiasis]]).
3.  **Ulcerative form:** Dominated by extensive tissue necrosis, deep ulceration, and severe scarring. 

#### Complications
*   **Mutilation:** Progressive destruction of local tissues, especially cartilage (e.g., nose and ears), leads to severe disfigurement. 
*   **Malignant Transformation:** Long-standing, chronic scarred lesions carry a significant risk of undergoing malignant change into [[squamous cell carcinoma]].

#### Histopathology
*   **Tuberculoid granulomas:** The upper dermis features classic tubercles composed of epithelioid cells, Langhans giant cells, and a peripheral cuff of [[lymphocytes]] and mononuclear cells.
*   **Caseation necrosis:** Because of the patient's high immunity, caseation necrosis is typically minimal or completely absent.
*   **Epidermal Changes:** The overlying epidermis may be thinned and atrophic, or it may demonstrate significant pseudoepitheliomatous hyperplasia.
*   **Microbiology:** Acid-fast bacilli are notoriously difficult to find, being present in less than 10% of standard acid-fast stained sections. [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) can detect mycobacterial DNA in about 25% of cases, and tissue cultures are positive in approximately 50% of cases. 

#### Differential Diagnosis

| Feature | Lupus Vulgaris | Discoid Lupus Erythematosus |
| :--- | :--- | :--- |
| **Primary Morphology** | Indurated plaque with deep-seated nodules at the periphery. | Non-indurated plaque with hyperpigmented borders and adherent scales. |
| **Follicular Plugs** | Absent. | Conspicuous; displays positive carpet tack sign. |
| **Scarring** | Depigmented, atrophic center where **new nodules** actively reappear. | Atrophic scarring with depigmentation, but **no** new nodules within the scar. |
| **Diascopy** | Positive for apple jelly nodules. | Negative for apple jelly nodules. |

*Other differentials include [[sarcoidosis]], [[Syphilis|tertiary syphilis]], deep fungal infections, and [[leishmaniasis]].*

#### Management and Treatment
Treatment relies on the aggressive use of antitubercular therapy (ATT) to eradicate the infection, supplemented by surgical interventions for residual damage. 

| Phase | Duration | Pharmacotherapy (Daily Dosing) |
| :--- | :--- | :--- |
| **Intensive Phase** | 8 weeks (2 months) | [[Isoniazid]] (5 mg/kg), [[Rifampicin]] (10 mg/kg), [[Ethambutol]] (15 mg/kg), [[Pyrazinamide]] (30 mg/kg). |
| **Maintenance Phase** | 16 weeks (4 months) | Isoniazid (5 mg/kg), Rifampicin (10 mg/kg). |

*   **Surgical Intervention:** Once medical therapy controls the active infection, residual, persistent lupoid nodules or severely scarred tissue may require surgical excision, cryotherapy, or electrocautery.

***

**💡 FUN MEMORY AID: L.U.P.U.S.**
To remember the key characteristics of **LUPUS** Vulgaris:
*   **L** - **Location** is mostly the face and buttocks.
*   **U** - **Ulceration** and scarring (with new nodules forming *inside* the scar).
*   **P** - **Paucibacillary** (high cell-mediated immunity; AFB stains usually negative).
*   **U** - **Under glass** (Diascopy) shows Apple Jelly nodules.
*   **S** - **Squamous cell carcinoma** risk in chronic scars.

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
