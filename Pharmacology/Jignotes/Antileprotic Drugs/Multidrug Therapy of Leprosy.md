---
status: pending
tags: []
subject: Pharmacology
topic: Antileprotic Drugs
up: 1053
---

# Multidrug Therapy of Leprosy

### Multidrug Therapy (MDT) of [[Leprosy]]

Leprosy (also known as Hansen's disease) is a chronic infectious disease caused by the obligate intracellular pathogen *[[Mycobacterium leprae]]*. Because *Mycobacterium leprae* has a long doubling time and undergoes reductive evolution, prolonged treatment is necessary. The [[World Health Organization#World Health Organization|World Health Organization]] ([[WHO]]) mandates [[multidrug therapy]] ([[Multidrug Therapy of Leprosy\|MDT]]) as the standard of care for all leprosy cases.

#### Rationale for Multidrug Therapy
The implementation of MDT over monotherapy serves several critical clinical objectives:
*   **Rapid Non-contagiousness:** Swiftly kills dividing bacilli, making the patient non-infectious as early as possible.
*   **Prevention of Resistance:** Reduces the likelihood of developing drug-resistant bacilli (overcomes pre-existing primary resistance).
*   **Decreased Duration:** Significantly shortens the total duration of effective antimicrobial therapy.
*   **Prevention of Relapse:** Ensures complete eradication of the pathogen to prevent disease recurrence.

> [!warning] Diagram Alert
> flowchart showing the rationale and clinical benefits of multidrug therapy in leprosy management

---

### Classification of Leprosy for Treatment Purposes
To simplify treatment at the field level, the WHO reclassified leprosy in 1998 into three main categories based on clinical presentation and skin smear tests:

| Clinical Classification | Diagnostic Criteria |
| :--- | :--- |
| **Single lesion paucibacillary leprosy (SLPB)** | Characterized by a solitary cutaneous lesion. Skin smear is negative for *Mycobacterium leprae*. |
| **Paucibacillary leprosy (PB)** | Characterized by 2 to 5 skin lesions. Skin smear is negative. |
| **Multibacillary leprosy (MB)** | Characterized by >6 skin lesions OR any case that is skin smear positive. |

---

### First-Line Antileprotic Drugs
The core of MDT consists of three primary oral agents. 

*Mnemonic to remember first-line drugs:* **RDC** (**R**estricts **D**isease **C**ompletely)
1. **R**ifampicin
2. **D**apsone
3. **C**lofazimine

#### 1. [[Rifampicin]] (or [[Rifampin]])
*   **Mechanism & Efficacy:** Highly active, broad-spectrum bactericidal drug. It is the most rapidly bactericidal agent against *Mycobacterium leprae* in current regimens.
*   **Clinical Note:** Due to its high kill rate, it causes massive release of bacterial antigens. As a result, it is usually avoided during a reversal reaction or in patients with active erythema nodosum leprosum. 

#### 2. [[Dapsone]]
*   **Mechanism & Efficacy:** A structural analogue of para-aminobenzoic acid (PABA) that acts as a bacteriostatic drug by inhibiting folate synthesis.
*   **Adverse Effects:** The most prominent side effect is dose-related haemolysis, which is especially severe in patients with G-6-PD deficiency. 

#### 3. [[Clofazimine]]
*   **Mechanism & Efficacy:** Primarily a bacteriostatic drug against *Mycobacterium leprae*. 
*   **Unique Benefits:** Possesses distinct anti-inflammatory effects, making it highly valuable for treating reversal reactions and erythema nodosum leprosum.
*   **Adverse Effects:** Strongly associated with cosmetic side effects, specifically reddish-black skin pigmentation (discoloration of bodily secretions) and [[ichthyosis]] (dry, scaly skin).

---

### Standard MDT Regimens
The duration and drug combinations depend directly on the clinical classification of the disease. 

| Leprosy Type | Standard Regimen | Treatment Duration |
| :--- | :--- | :--- |
| **Multibacillary leprosy (MB)** | Rifampicin + Clofazimine + Dapsone | **12 months** |
| **Paucibacillary leprosy (PB)** | Rifampicin + Dapsone | **6 months** |

*Note: For single-lesion PB, specialized single-dose regimens (like Rifampicin + Ofloxacin + Minocycline) are sometimes utilized based on regional guidelines, but standard PB/MB protocols dictate the bulk of global therapy.*

---

### Second-Line Drugs & Alternative Therapies
Alternative therapies are implemented in cases of [[drug resistance]], severe adverse reactions, or for shorter-term clinical trials. 

*   **[[Fluroquinolones|Fluoroquinolones]]:** [[Ofloxacin]], [[Moxifloxacin]], and [[Levofloxacin]] display potent bactericidal activity against *Mycobacterium leprae*. 
    *   *Alternative Short-Term Regimen:* Ofloxacin 400 mg + Rifampicin 600 mg daily for 28 days (evaluated in short-term clinical trials).
*   **[[Minocycline]]:** A highly lipophilic tetracycline with significant activity against *Mycobacterium leprae*. Used in combination regimens (100 mg daily) to shorten treatment duration.
    *   *Contraindications:* Avoid in children and pregnant women.
*   **[[Clarithromycin]]:** A macrolide antibiotic that serves as another effective second-line option.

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
