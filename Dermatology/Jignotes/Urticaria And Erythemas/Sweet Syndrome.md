---
status: pending
tags: []
subject: Dermatology
topic: Urticaria And Erythemas
up: 187
---

# Sweet Syndrome

### Sweet Syndrome (Acute Febrile Neutrophilic Dermatosis)

**Sweet syndrome** is a reactive condition belonging to the spectrum of reactive neutrophilic dermatoses. It is characterized by the abrupt onset of painful, erythematous, edematous plaques accompanied by fever and a dense dermal neutrophilic infiltrate. 

#### Epidemiology
*   **Age and Gender:** Primarily affects adults. In young adults, females outnumber males by 3:1. In patients older than 50 years and in cases associated with underlying malignancy, the gender ratio is equal (1:1). In children, boys and girls are equally affected.
*   **Seasonality:** In Europe, cases are more common in the spring and fall.

#### Clinical Subtypes
Sweet syndrome is classified into four main subtypes based on its pathogenesis:
1.  **Classic Sweet syndrome** (71% of cases).
2.  **Inflammatory disease-associated Sweet syndrome** (16% of cases).
3.  **Malignancy-associated Sweet syndrome** (11% of cases): Often associated with [[leukemia]]; cutaneous lesions are more likely to be bullous, necrotic, and may show clinical overlap with [[Adnexal Tumours|pyoderma gangrenosum]].
4.  **Pregnancy-associated Sweet syndrome** (2% of cases).

#### Clinical Features
**Cutaneous Manifestations:**
*   **Primary Lesions:** Abrupt onset of sharply marginated, tender, erythematous or violaceous, elevated plaques or nodules ranging from 2 to 10 cm in diameter. 
*   **Appearance:** Plaques may appear intensely edematous (pseudovesicular) or indurated. The surface may develop true vesiculation or pustulation secondary to massive dermal edema and intense inflammatory infiltrate. 
*   **Distribution:** Typically involves the face, neck, upper trunk, and upper extremities. Lesions can also be localized specifically to the cheeks. 
*   **Symptoms:** Lesions are typically painful or burning, but do not itch. 
*   **Atypical variants:** Deep necrosis mimicking [[necrotizing fasciitis]], or extremely large lesions resembling giant cellulitis can occur, especially in immunocompromised individuals. 
*   **Associated Phenomena:** Pathergy and koebnerization after trauma or ultraviolet B (UVB) exposure can occur infrequently. 

**Systemic Manifestations:**
Systemic findings are present in more than 75% of patients.
*   **Fever:** The most common systemic sign, present in 50–80% of patients.
*   **Musculoskeletal:** [[Arthritis]], arthralgias, or myalgias occur in 33–66% of cases. Multifocal sterile osteomyelitis may also occur.
*   **Ocular:** Approximately 30% of patients develop [[conjunctivitis]] or [[episcleritis]]. Other manifestations include periorbital inflammation, dacryoadenitis, [[glaucoma]], and peripheral ulcerative keratitis.
*   **Mucosal:** Oral lesions resembling aphthae appear in 2–3% of classic cases, but in ≥10% of cases associated with hematologic malignancy.
*   **Other Organs:** Pulmonary involvement (cough, dyspnea, infiltrates, pleural effusions), cardiac, renal, hepatic, intestinal, and neurologic involvement can rarely occur.

#### Histopathology
*   **Hallmark Findings:** Nodular and diffuse neutrophilic infiltration within the dermis without primary [[vasculitis]].
*   **Associated Features:** Prominent karyorrhexis (nuclear dust from fragmented neutrophils) and massive papillary dermal edema. 

> [!warning] Diagram Alert
> Microscopic representation showing normal epidermis, marked papillary dermal edema, and a dense, diffuse neutrophilic infiltrate in the mid-to-upper dermis with karyorrhexis

#### Diagnostic Criteria
To confidently diagnose Sweet syndrome, a patient must meet **both major criteria** and **two of the four minor criteria**.

| Criteria Type | Specific Clinical/Laboratory Findings |
| :--- | :--- |
| **Major Criteria** | 1. Abrupt onset of erythematous plaques or nodules, occasionally with vesicles, pustules, or bullae. <br> 2. Nodular and diffuse neutrophilic infiltration in the dermis with karyorrhexis and massive papillary dermal edema. |
| **Minor Criteria** | 1. Preceded by a respiratory infection, gastrointestinal tract infection, or vaccination, or associated with a condition like malignancy, inflammatory disease, or pregnancy. <br> 2. Accompanied by fever and constitutional symptoms. <br> 3. Laboratory findings indicating systemic inflammation (e.g., [[leukocytosis]] with neutrophilia). <br> 4. Excellent clinical response to systemic corticosteroids. |

*Note: True target lesions are absent in Sweet syndrome, helping differentiate it clinically from [[erythema multiforme]].*

#### Differential Diagnosis
*   **[[Erythema Nodosum]] (EN):** EN presents with tender nodules, typically on the anterior shins, and histology shows a septal panniculitis. However, erythema nodosum and Sweet syndrome share triggers (URI, pregnancy, malignancy, IBD) and can occasionally occur simultaneously in the same patient (sometimes termed subcutaneous Sweet syndrome).
*   **Erythema Multiforme (EM):** Distinguished by classic target lesions and distinct histopathology (epidermal necrosis, vacuolar interface dermatitis).
*   **Bowel Bypass Syndrome:** Identical histology and similar symptoms (fever, arthritis), but tightly linked to prior gastric bypass surgery.
*   **Pyoderma Gangrenosum (PG):** Leukemia-associated Sweet syndrome can have dusky, necrotic lesions that clinically and histologically overlap heavily with PG.

#### Management & Treatment

**First-line Therapy:**
*   **Systemic corticosteroids:** The standard of care. Oral prednisone is initiated at approximately 1 mg/kg/day. This typically results in dramatic resolution of both fever and cutaneous lesions within days. Treatment must be continued and slowly tapered over several weeks to prevent relapse.

**Alternative & Steroid-Sparing Agents:**
For chronic, recurrent, or steroid-refractory disease, several systemic agents are useful:
*   Potassium iodide
*   Colchicine
*   [[Dapsone]]
*   Sulfapyridine
*   [[Doxycycline]]
*   [[Clofazimine]]
*   [[Cyclosporine]]
*   Nonsteroidal anti-inflammatory drugs (NSAIDs)

> **Mnemonic for Sweet Syndrome:** **SWEET**
> **S**ystemic symptoms (Fever, arthralgia/arthritis)
> **W**hite blood cells elevated (Neutrophilia)
> **E**dema and Erythema (massive papillary dermal edema)
> **E**xtracutaneous involvement (Eyes, lungs, joints)
> **T**herapy (rapid response to systemic corticosteroids)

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
