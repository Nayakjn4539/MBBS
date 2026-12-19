---
status: pending
tags: []
subject: Community medicine - kpark
topic: Communicable Diseases - Surface Infections
up: 88.1
---

# Testing criteria for HIV infection under Integrated Counselling

### **Core Principles of HIV Testing (The 5 C's)**
Testing at any Integrated Counselling and Testing Centre (ICTC) strictly follows the **WHO's 5 C's** principle to protect the rights and dignity of the individual.

1.  **<u>C</u>**onsent: Informed consent must be obtained before testing (Opt-in or Opt-out).
2.  **<u>C</u>**onfidentiality: The privacy of the individual and their test results must be strictly maintained.
3.  **<u>C</u>**ounselling: High-quality pre-test, post-test, and follow-up counselling must be provided.
4.  **<u>C</u>**orrect test results: Ensuring quality assurance in laboratory procedures.
5.  **<u>C</u>**onnection: Linking individuals to HIV prevention, treatment, and care services (ART centers). 

### **Testing Strategies for HIV (ICTC Criteria)**
The selection of the testing strategy depends on the **objective of the test** (e.g., blood donation vs. diagnosis) and the **clinical status** of the patient. India follows a specific three-strategy algorithm using tests with different antigens or principles.

| Strategy | Number of Tests Required | Indication / Target Group | Interpretation & Action |
| :--- | :--- | :--- | :--- |
| **Strategy I** | **One** Test | **Blood Banks** (Screening donated blood / organs) | If the test is reactive, the blood unit is considered positive and is **discarded** to ensure transfusion safety. |
| **Strategy II** | **Two** Tests (using different antigens/principles) | **Symptomatic Patients** (showing AIDS-defining illnesses) & **Surveillance** | If the 1st test is reactive, a 2nd test is done. If both are reactive, the patient is diagnosed as HIV positive. |
| **Strategy III** | **Three** Tests (using different antigens/principles) | **Asymptomatic Individuals** (General population, ANC mothers, walk-in clients) | If 1st test is reactive, 2nd and 3rd are done. **All three must be reactive** to declare an asymptomatic person HIV positive. |

> **💡 Mnemonic for HIV Testing Strategies: "1-2-3 B-S-A"**
> *   **1** Test for **<u>B</u>**lood bank (Strategy I)
> *   **2** Tests for **<u>S</u>**ymptomatic (Strategy II)
> *   **3** Tests for **<u>A</u>**symptomatic (Strategy III)

> [!warning] Diagram Alert
> Flowchart algorithm demonstrating Strategy III for asymptomatic individuals, showing the progression from Test 1 to Test 2 and Test 3, indicating the protocol for reactive vs. non-reactive results at each stage.

### **Categories of Testing Approaches**
1.  **Client-Initiated Counselling and Testing (Opt-in):** Clients voluntarily walk into an ICTC of their own free will to get tested. 
2.  **Provider-Initiated Testing and Counselling (PITC / Opt-out):** The healthcare provider recommends the test as part of routine clinical care (e.g., for pregnant women in ANC clinics or TB patients). The test is performed unless the patient explicitly declines (opts out).

### **Testing Protocols & Kits Used**
The initial screening under the national program utilizes the **E/R/S Battery**:
*   **E**LISA: Most sensitive, commonly used as the first screening test.
*   **R**apid Tests: Used for quick, point-of-care testing (e.g., dot blot, agglutination).
*   **S**imple Tests: Easy to perform in peripheral settings.

**Confirmatory Testing:** 
*   **Adults:** **Western Blot Assay** is the highly specific gold standard confirmatory test. It detects specific viral core proteins (p24) and envelope glycoproteins (gp41).
*   **Infants (< 18 months):** Maternal IgG antibodies cross the placenta, making standard antibody tests unreliable in newborns. Diagnosis is confirmed via **HIV-DNA PCR** (Early Infant Diagnosis) at 6 weeks of age.

### **Clinical Relevance**
*   **TB-HIV Co-ordination:** Because TB is the most common opportunistic infection in PLHIV in India, PITC is universally offered to all presumptive and diagnosed TB cases. 
*   **PMTCT (Prevention of Parent-To-Child Transmission):** Testing criteria explicitly mandate screening all pregnant women (Strategy III using Opt-out approach) to prevent vertical transmission through early initiation of maternal ART (Triple ARV Prophylaxis).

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
