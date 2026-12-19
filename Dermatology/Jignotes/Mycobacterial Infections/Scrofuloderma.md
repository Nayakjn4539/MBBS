---
status: pending
tags: []
subject: Dermatology
topic: Mycobacterial Infections
up: 68
---

# Scrofuloderma

### Pathogenesis and Etiology

Scrofuloderma (also known as tuberculosis cutis colliquativa) is a form of [[cutaneous tuberculosis]] that occurs via **direct contiguous extension** to the skin from an underlying endogenous tuberculous focus. 

*   **Underlying Foci:** Most frequently arises from underlying infected [[lymph nodes]] (especially cervical lymph nodes), but can also originate from underlying bone, joints, or epididymis.
*   **Immunological Status:** Occurs due to the reactivation of dormant tubercle bacilli in individuals who are sensitized to the bacilli but have a lowered [[Cell Mediated Immunity]]. It is generally considered a multibacillary form of the disease.
*   **Epidemiology:** It is the most common form of cutaneous tuberculosis seen in children.

### Clinical Features

The natural history and morphological evolution of Scrofuloderma is highly characteristic, slowly progressing through distinct stages:

1.  **Initial Stage:** Begins as a firm, painless, freely movable subcutaneous nodule or deep swelling. Skin temperature over the mass is *not* increased (classic presentation of a **[[Tuberculosis of Spine (Clinical Features and Cold Abscess)#Cold Abscess|cold abscess]]**).
2.  **Fixation:** The nodule enlarges, undergoes suppuration, softens, and eventually becomes tethered and attached to the overlying skin.
3.  **Ulceration and Sinus Formation:** The skin breaks down, resulting in linear or serpiginous ulcers characterized by **bluish, undermined edges** and a floor lined with pale granulation tissue. Multiple sinus tracts form, discharging a watery or purulent, caseous material.
4.  **Resolution:** Healing is notoriously slow and results in characteristic puckered, fibrotic, **cord-like scars** (cribriform scars), which often allow for retrospective diagnosis years later.

**Mnemonic for Clinical Progression of Scrofuloderma: SCARS**
*   **S**ubcutaneous, freely movable mass initially
*   **C**old abscess formation (no localized heat)
*   **A**ttached to the overlying skin eventually
*   **R**upture forming sinuses and ulcers with bluish undermined edges
*   **S**cars (characteristic cord-like/cribriform scarring)

> [!warning] Diagram Alert
> Illustration showing the anatomical progression of Scrofuloderma from an underlying infected cervical lymph node, forming a cold abscess that ruptures through the epidermis, creating a sinus tract and an ulcer with bluish undermined edges

### Sites of Predilection

Lesions correspond strictly to the anatomical location of the underlying tuberculous focus:
*   **Most Common:** Neck region over the cervical lymph nodes (tonsillar, submandibular, preauricular, postauricular, occipital, and supraclavicular nodes).
*   **Other Lymph Nodes:** Axillary lymph nodes, inguinal lymph nodes, parasternal lymph nodes, and epitrochlear lymph nodes.
*   **Musculoskeletal:** Legs (arising from underlying tuberculous osteomyelitis) and skin overlying the sternoclavicular joint.

### Histopathology

A biopsy from the center or edge of the lesion will show distinct microscopic zones:
*   **Central Area:** Shows massive ulceration, [[suppurative inflammation]], and abscess formation primarily composed of polymorphonuclear leukocytes (PMNs) and necrotic debris.
*   **Periphery and Lower Dermis:** Reveals classic **tuberculoid granulomas** with prominent caseation necrosis. The granulomas are composed of epithelioid cells, [[lymphocytes]], and an abundance of Langhans giant cells.
*   **Microbiology:** Acid-fast bacilli (AFB) are abundant and easily identified in early lesions, though they become sparse and progressively harder to demonstrate as the lesion ages and massive caseation necrosis sets in.

### Diagnosis and Investigations

Diagnosis is heavily reliant on clinical morphology supplemented by laboratory evaluation:
*   **History:** Prior history of systemic tuberculosis, pulmonary scarring/calcifications on chest X-ray, or known [[extra-thoracic Tuberculosis#Tuberculous Lymphadenitis|tuberculous lymphadenitis]].
*   **[[Tuberculosis\|Mantoux test]]:** Usually strongly positive, indicating delayed hypersensitivity, although its diagnostic value can be blurred by previous BCG vaccination.
*   **Microbiology:** Direct demonstration of AFB on [[National Tuberculosis Elimination Program|Ziehl-Neelsen stain]] from sinus discharge or tissue smear. 
*   **Culture:** Isolation of *[[Mycobacterium tuberculosis]]* on Lowenstein-Jensen medium (takes 4 to 6 weeks) provides definitive proof.
*   **Molecular Tests:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) for specific mycobacterial DNA offers rapid confirmation. 

### Differential Diagnosis

Scrofuloderma must be clinically differentiated from other causes of chronic, draining sinuses and deep nodules:

| Disease | Distinguishing Features |
| :--- | :--- |
| **Atypical mycobacterial infection** | E.g., *Mycobacterium marinum*; often presents with a history of aquatic exposure; culture required for definitive differentiation. |
| **[[Sporotrichosis]]** | History of trauma (e.g., thorn prick); presents with nodules spreading linearly along lymphatic drainage; culture yields *Sporothrix schenckii*. |
| **[[Actinomycosis]]** | Characterized by "lumpy jaw" with draining sinuses discharging yellow sulfur granules. |
| **[[Hidradenitis suppurativa]]** | Chronic, recurrent boils, sinus tracts, and scarring primarily in intertriginous areas (axillae, groin); lacks caseating granulomas. |
| **[[Lymphogranuloma venereum]]** | Sexually transmitted; favors the inguinal/perineal areas exclusively; positive serology for *[[Chlamydia trachomatis]]*. |
| **Syphilitic gumma** | Solitary or small group of lesions; lacks caseation necrosis; positive treponemal serology. |

### Treatment 

Management requires a dual approach: eradication of the mycobacterial infection and management of the necrotic tissue.

1. **Antitubercular therapy (ATT):** The mainstay of treatment is a standard short-course chemotherapy regimen. 
    *   **Intensive Phase (2 months):** Four drugs—[[Isoniazid]] (5 mg/kg), [[Rifampicin]] (10 mg/kg), [[Ethambutol]] (15 mg/kg), and [[Pyrazinamide]] (30 mg/kg) administered daily.
    *   **Maintenance Phase (4-7 months):** Two drugs—Isoniazid and Rifampicin given daily. 
2. **Surgical Intervention:** Due to the extensive necrosis, tissue destruction, and matted lymph nodes, surgical intervention (excision, incision, and drainage of the cold abscess) is frequently required alongside medical therapy to facilitate healing and remove necrotic debris.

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
