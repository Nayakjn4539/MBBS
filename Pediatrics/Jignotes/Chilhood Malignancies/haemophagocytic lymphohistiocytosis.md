---
status: pending
tags: []
subject: Pediatrics
topic: Chilhood Malignancies
up: 441
---

# haemophagocytic lymphohistiocytosis

### Hemophagocytic Lymphohistiocytosis (HLH)

**Introduction**
[[Hemophagocytic lymphohistiocytosis]] (HLH) is an aggressive, potentially fatal, and life-threatening condition caused by an uncontrolled and ineffective hyperinflammatory response to various precipitants. It is characterized by the prolonged activation of [[lymphocytes]] and [[macrophages]], leading to a massive release of cytokines (hypercytokinemia) and multiorgan damage. 

**Classification and Etiology**
*   **Primary (Familial) HLH:** 
    *   Inherited via autosomal recessive inheritance.
    *   Typically presents in early infancy and is fatal without definitive treatment.
    *   Associated with specific gene mutations (e.g., PERF, SAP, MUNC mutations) that impair natural killer (NK) cells and cytotoxic T cells function.
    *   May be associated with primary immune deficiencies like Chediak-Higashi syndrome.
*   **Secondary (Reactive) HLH:** 
    *   Triggered by an underlying condition or precipitant in older children.
    *   *Infections:* Viral (especially [[Epstein-Barr virus]] (EBV), [[human immunodeficiency virus]] (HIV)), Bacterial ([[tuberculosis]], [[Enteric Fever|typhoid]]), Parasitic ([[malaria]], Kala azar).
    *   *Rheumatological Illnesses:* [[Systemic lupus erythematosus]] (SLE), systemic juvenile idiopathic arthritis (SJIA), [[Kawasaki disease]] (often referred to as Macrophage Activation Syndrome in this context).
    *   *Malignancies:* [[Acute lymphoblastic leukemia]] (ALL), [[non-Hodgkin lymphoma]] (NHL).
    *   *Drugs:* Complication of [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].

**Pathophysiology**
*   Defects in the function of natural killer (NK) cells and cytotoxic T cells lead to an inability to clear infected or malignant cells and terminate the immune response.
*   This failure results in the continuous activation of macrophages and [[T cells]], leading to a massive production of proinflammatory cytokines (like interferon-gamma, tumor necrosis factor-alpha, and [[interleukins]]).
*   The resulting hypercytokinemia ("cytokine storm") causes severe tissue damage, hemophagocytosis (phagocytosis of normal blood cells by activated macrophages in the reticuloendothelial system), and multiorgan dysfunction.

**Clinical Features**
A high index of suspicion is required. Think of HLH in any infection presenting with unusual toxicity, multisystem involvement, falling blood counts, and a paradoxically decreasing ESR (ESR).
*   **Constitutional:** Unremitting, nonresponding [[fever]].
*   **Organomegaly:** Massive splenomegaly (84%) and [[Chronic Liver Disease|hepatomegaly]] (90%).
*   **Hematological:** Cytopenias (presenting as severe [[Definition and Classification of Anemia|anemia]], bleeding, and recurrent infections).
*   **Neurological (47%):** Encephalopathy, [[seizures]], unusual irritability, or coma.
*   **Others:** Skin rash (43%), generalized lymphadenopathy (42%), liver failure (with [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]] and [[Clotting Factors|coagulopathy]]), [[acute kidney injury]], and [[acute respiratory distress syndrome]] (ARDS).

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic algorithm for Hemophagocytic Lymphohistiocytosis integrating clinical features and the 8 diagnostic criteria

**Diagnostic Criteria (Revised HLH Criteria)**
A diagnosis of HLH is established if **ONE** of the following two conditions is fulfilled:
1.  **Molecular Diagnosis:** Identification of an HLH-associated gene mutation.
2.  **Clinical/Laboratory Criteria:** At least **5 out of the following 8 criteria** must be met:
    *   Fever
    *   Splenomegaly
    *   Cytopenias (affecting $\ge$ 2 of 3 lineages in the peripheral blood):
        *   [[Hemoglobin]] < 9.0 g/dL (in infants < 4 weeks: < 10.0 g/dL)
        *   [[Platelets]] < 100,000 /mm$^3$
        *   [[Leukocyte Classification#Neutrophils|Neutrophils]] < 1,000 /mm$^3$
    *   [[Hypertriglyceridemia]] (fasting triglycerides $\ge$ 265 mg/dL) and/or hypofibrinogenemia (fibrinogen $\le$ 1.5 g/L)
    *   Hemophagocytosis demonstrated in the bone marrow, [[spleen]], or [[lymph nodes]] (with no evidence of underlying malignancy on the smear).
    *   Low or absent natural killer (NK) cell activity.
    *   Ferritin $\ge$ 500 $\mu$g/L.
    *   Soluble CD25 (soluble interleukin-2 receptor) $\ge$ 2,400 U/mL.

**Treatment and Management**
Though life-threatening, prompt diagnosis and immediate treatment can reverse the disease process.
*   **Initial/Acute Phase Protocol (8 weeks):**
    *   [[Etoposide]] (a pro-apoptotic chemotherapeutic agent)
    *   [[Dexamethasone]] (high-dose corticosteroid to suppress hyperinflammation)
    *   [[Cyclosporine]] (immunosuppressant)
    *   *Clinical Tip:* In resource-limited settings or when facing imminent life-threatening deterioration pending final confirmation, many patients show an excellent response to early initiation of dexamethasone alone.
*   **Supportive Care:**
    *   Treatment of any identified underlying trigger/infection (e.g., antivirals, antibiotics).
    *   Multiple transfusions of blood components (packed red blood cells, platelets, [[Blood|fresh frozen plasma]]) to manage cytopenias and coagulopathy.
    *   Prophylaxis against opportunistic infections using sulfamethoxazole-trimethoprim (for *P. jirovecii*) and [[fluconazole]] (for fungal infections).
*   **Definitive/Continuation Phase:**
    *   [[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (HSCT) is the definitive cure, especially recommended for primary/familial HLH or relapsing/refractory secondary HLH.
    *   Antithymocyte globulin (ATG) may also play a role in specific familial cases prior to transplant.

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
