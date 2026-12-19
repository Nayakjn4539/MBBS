---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 77
---

# Epstein-Barr Virus

### Microbiology and Pathogenesis
Epstein-Barr virus (EBV) is a DNA virus belonging to the γ-herpesvirus family. 
*   **Cellular Tropism:** The virus primarily infects human mucosal epithelial cells and [[B lymphocytes]].
*   **Disease Latency:** EBV establishes a latent, lifelong persistent infection within the host. The virus copies its viral DNA into host cells during cell replication and intermittently enters a productive phase to release infectious virions. 
*   **Immune Evasion:** The expression of the EBV nuclear antigen 1 (EBNA-1) viral gene product prevents a robust cytotoxic T-lymphocyte response, enabling the virus to maintain its persistent infection.

> [!warning] Diagram Alert
> Flowchart demonstrating the transmission, cellular targets (epithelial cells and B lymphocytes), and latent versus lytic cycles of the Epstein-Barr virus

---

### Infectious Mononucleosis (IM) / Glandular Fever
[[Infectious Mononucleosis]] is the classic clinical manifestation of primary EBV infection.

#### Clinical Features
*   **The Classic Triad:** Patients typically present with the classic triad of [[fever]], pharyngitis, and posterior cervical lymphadenopathy. 
*   **Mucocutaneous Manifestations:** Cutaneous and mucous membrane lesions appear in approximately 10% of IM patients. 
    *   **Exanthems:** A macular or morbilliform eruption is the most common presentation, occurring primarily on the trunk and upper extremities, especially in children.
    *   **Ampicillin Rash:** A prominent maculopapular rash is characteristically triggered if the patient is erroneously treated with ampicillin for their pharyngitis.
    *   **Oral Lesions:** Forchheimer spots are distinctive pinhead-sized petechiae (typically 5 to 20 in number) located at the junction of the soft and hard palate.
    *   **Other Findings:** Edema of the eyelids and transient cold urticaria (occurring in 5% of IM patients) can also be observed. Less commonly, eruptions may be urticarial, vesicular, bullous, or purpuric.

*Mnemonic for Infectious Mononucleosis features: **EBV***
*   **E**nlarged nodes (posterior cervical lymphadenopathy)
*   **B**urning throat (pharyngitis)
*   **V**ery high fever / **V**iral exanthem

#### Diagnosis and Laboratory Findings
| Laboratory Parameter | Typical Findings in Infectious Mononucleosis |
| :--- | :--- |
| **Complete Blood Count** | Absolute lymphocytosis (>50%), monocytosis, and elevated white blood cell count (10,000 to 40,000 cells/mm³). |
| **Peripheral Smear** | Presence of abnormally large, atypical lymphocytes. |
| **Liver Function Tests** | Frequently elevated. |
| **Serology (Non-specific)** | Heterophile antibodies are present in 95% or more of cases. |
| **Serology (EBV-specific)** | High titers of IgM antibodies to early antigen (EA) and viral capsid antigen (VCA) during acute primary infection. Antibodies to VCA and EBNA appear during recovery and persist for years. |

#### Treatment
*   Management is primarily supportive, as most patients require no specific therapy.
*   [[Acyclovir]] is active against EBV in vitro but is not effective in altering the length or severity of the clinical disease.
*   If severe pharyngeal involvement causes airway encroachment, a short 4-day course of systemic corticosteroids (40–60 mg/day of prednisone) is highly useful.

---

### Oral Hairy Leukoplakia (OHL)
[[Oral hairy leukoplakia]] is a distinctive mucocutaneous condition strongly associated with [[human immunodeficiency virus]] (HIV) infection and other states of chronic immunosuppression. 

*   **Morphology:** It presents as poorly demarcated, corrugated white plaques characteristically located on the lateral aspects of the tongue. When present on other areas of the oral mucosa, it appears as flat white plaques without the typical corrugations.
*   **Differentiation from Thrush:** Unlike [[Candidiasis-Oral|oral candidiasis]] (thrush), the lesions of OHL cannot be removed by firm scraping with a tongue blade.
*   **Pathogenesis:** EBV does not establish latency in the basal cell layer; instead, the disease is maintained by repeated direct infection of the oral epithelium by the virus. Chronically immunosuppressed patients continuously shed EBV in their oral secretions.
*   **Treatment:** OHL is usually asymptomatic and requires no treatment. If treatment is desired, applications of podophyllin, topical tretinoin gel, or high-dose oral acyclovir (400 mg five times daily) are effective, though lesions recur upon discontinuation.

---

### EBV-Associated Dermatoses and Syndromes
EBV is linked to a wide spectrum of cutaneous and systemic disorders:

1.  **Gianotti-Crosti Syndrome (GCS):** EBV is the leading cause of this syndrome worldwide, presenting as an asymptomatic papular eruption in primary EBV infection.
2.  **Papular-Purpuric Glove-and-Stocking Syndrome:** A specific viral exanthem pattern seen during asymptomatic primary EBV infection.
3.  **Hydroa Vacciniforme (HV):** A photosensitive eruption. A severe subset of HV manifests with facial swelling, indurated nodules, progressive ulcers, and hypersensitivity to mosquito bites, which can precede an EBV-associated natural killer cell lymphoma or T-cell lymphoma. Both typical and severe forms are EBV-associated.
4.  **Hypersensitivity Reactions:** EBV causes enhanced insect bite reactions and is infrequently associated with the reactivation of drug-induced hypersensitivity syndrome (DIHS/DRESS). EBV may also trigger [[erythema multiforme]].
5.  **Vascular Conditions:** Chronic EBV infection is associated with [[leukocytoclastic vasculitis]] and large-vessel arteritis in immunodeficient patients.

---

### EBV-Associated Malignancies and Proliferative Disorders
Due to its ability to immortalize B cells and evade host immunity, EBV is an oncogenic virus heavily implicated in several benign and malignant neoplastic processes:

*   **Lymphomas and Carcinomas:** [[Burkitt Lymphoma|Burkitt's lymphoma]], [[Hodgkin Lymphoma|Hodgkin disease]], and [[Nasopharyngeal carcinoma]]. In the setting of WHIM syndrome and general immunosuppression, patients are at high risk for EBV-induced lymphomas.
*   **Histiocytic and T-cell Proliferations:**
    *   Kikuchi disease (histiocytic necrotizing lymphadenitis).
    *   Angioimmunoblastic T-cell lymphoma (AILD), an aggressive disease where EBV is heavily implicated.
    *   Cytophagic histiocytic panniculitis (CHP), where the malignant/lymphoma-associated cases are EBV positive.
*   **Smooth Muscle Tumors:** The virus is associated with leiomyomas and leiomyosarcomas, particularly in transplant recipients.
*   Lymphomatoid granulomatosis.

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
