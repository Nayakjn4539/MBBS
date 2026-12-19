---
status: pending
tags: []
subject: Dermatology
topic: Adverse Drug Reactions
up: 146
---
# Drug Reaction with Eosinophilia and Systemic Symptoms

### Overview of Drug Reaction with Eosinophilia and Systemic Symptoms (DRESS)

Drug Reaction with Eosinophilia and Systemic Symptoms (DRESS), identically known as Drug-Induced Hypersensitivity Syndrome (DIHS), is an acute, severe, and potentially life-threatening adverse drug reaction. It is characterized by a prolonged latency period, wide-spread cutaneous manifestations, prominent hematological abnormalities, and varied internal organ involvement. The estimated mortality rate is approximately 10%, most frequently secondary to severe hepatitis or multiorgan failure.

### Etiology and Implicated Drugs

The onset of DRESS is strongly linked to a specific subset of systemic medications. 

**Mnemonic for Common Culprits:** **"C-L-A-P-S"**
*   **C**arbamazepine
*   **L**amotrigine
*   **A**llopurinol
*   **P**henytoin / Phenobarbital
*   **S**ulfonamides

| Drug Class | Specific Offending Agents |
| :--- | :--- |
| **[[Anticonvulsants]]** | Phenobarbital, [[lamotrigine]], [[phenytoin]] (Dilantin), [[carbamazepine]] |
| **[[Sulfonamides]]** | [[Sulfamethoxazole]], [[sulfadiazine]], [[sulfasalazine]], [[dapsone]] |
| **Uricosuric agents** | Allopurinol |
| **Antiretrovirals** | [[HIV  AIDS\|Nevirapine]] |

### Pathogenesis

The pathophysiology of DRESS is complex and multifactorial, involving immunological dysfunction and viral interplay:
*   **Viral Reactivation**: A hallmark of DIHS is the frequent, sequential reactivation of latent herpesviruses, specifically Human Herpesvirus-6 (HHV-6), Human Herpesvirus-7 (HHV-7), [[Epstein-Barr virus]] (EBV), and [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (Cytomegalovirus). 
*   **Regulatory T Cell (Treg) Dysfunction**: Circulating Tregs expressing skin-homing molecules expand greatly during the early phases of the syndrome. These cells enter the skin and initially act to suppress the immune response. However, these Tregs become functionally deficient later in the disease course. 
*   **Delayed Autoimmunity**: The subsequent exhaustion and failure of Tregs explains the paradoxical tendency of DRESS reactions to relapse, recur, or fail to resolve quickly, as well as the later development of autoimmune phenomena (such as [[thyroiditis]]) months after the initial episode.

### Clinical Features

The clinical presentation is distinct due to its delayed onset and multisystem nature. 

*   **Latency Period**: Unlike simple exanthems, the onset of symptoms is characteristically delayed, typically presenting **3 to 6 weeks** after the initiation of the culprit drug.
*   **Cutaneous Manifestations**: 
    *   Patients often present with a generalized morbilliform exanthem or papulopustular rash.
    *   The rash can progressively evolve into an exfoliative dermatitis or [[erythroderma]].
    *   **Conspicuous facial edema** (swelling of the face) is a highly characteristic hallmark of the syndrome.
*   **Systemic Manifestations**:
    *   High [[fever]] (often the initial presenting symptom).
    *   Generalized lymphadenopathy (lymph node enlargement).
    *   **Visceral Organ Involvement**: The liver is most commonly affected (hepatitis), which can be severe and life-threatening. Other organ involvements include nephritis, pneumonitis, [[pericarditis]], [[myocarditis]], [[Acute Pancreatitis\|pancreatitis]], [[pleural effusion]], [[Rabies|encephalitis]], and [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]].

> [!warning] Diagram Alert
> Flowchart depicting the timeline of DRESS: Week 0 (Drug Initiation) -> Weeks 3-6 (Onset of fever, rash, facial edema) -> Weeks 6-8 (Viral reactivation & visceral damage) -> Months later (Potential autoimmune sequelae like thyroiditis)

### Diagnosis and Laboratory Findings

Because DRESS mimics a variety of infections and other severe cutaneous adverse reactions, a high index of suspicion and specific laboratory markers are necessary.

| Diagnostic Category | Expected Findings in DRESS |
| :--- | :--- |
| **Hematological** | Striking [[Pulmonary Eosinophilia\|eosinophilia]] (e.g., >1500/μL or >700/μL depending on criteria parameters). Higher peripheral eosinophil counts directly correlate with worse prognosis. |
| **Cellular** | [[Lymphocyte activation]] presenting as atypical lymphocytosis (resembling infectious mononucleosis). |
| **Hepatic / Renal** | Elevated liver transaminases (indicating hepatitis), elevated creatinine (indicating nephritis). |
| **In-Vitro Testing** | The Lymphocyte transformation test (LTT) is classically negative for the first 5-6 weeks, but becomes positive thereafter and remains positive for a year or more. |
| **Histopathology** | Often shows a dense inflammatory infiltrate. Notably, the histology may sometimes mimic cutaneous T-cell lymphoma (CTCL), serving as a classic example of a drug-induced pseudolymphoma. |

### Management and Treatment

*   **Immediate Drug Cessation**: The single most critical step is the immediate identification and withdrawal of the inciting agent.
*   **Absolute Contraindication**: Due to the severe, complex nature of the immune reaction, drug rechallenge must rarely/never be undertaken.
*   **Pharmacotherapy**: 
    *   Topical agents (e.g., [[Topical and Systemic Corticosteroids|corticosteroids]]) for localized skin symptom relief.
    *   Systemic corticosteroids are heavily relied upon to manage and suppress severe systemic complications and organ damage (e.g., severe hepatitis, pneumonitis).
*   **Monitoring**: Long-term follow-up is mandated due to the notorious tendency of the syndrome to relapse upon steroid tapering, and the risk of developing late-onset autoimmune diseases.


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
