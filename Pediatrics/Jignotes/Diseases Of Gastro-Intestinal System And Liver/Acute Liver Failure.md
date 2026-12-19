---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 284
---

# Acute Liver Failure

### Definition and Overview
Acute liver failure, also referred to as fulminant hepatic failure (FHF), is a rare but life-threatening condition characterized by rapid deterioration of liver function. It manifests with severe hepatocellular dysfunction and hepatic encephalopathy in a patient without previously recognized underlying chronic liver disease. 

### Etiology
The etiology of acute liver failure in children varies widely depending on age, geographic location, and underlying genetic predispositions.

*   **Toxins and Medications:** Paracetamol poisoning (Acetaminophen) is the most common cause of fulminant hepatic failure in the UK and Western nations. Other idiosyncratic drug reactions can also trigger it.
*   **Viral Infections:** Fulminant viral infections are a major cause globally. These primarily include Hepatitis A, B, and E viruses, as well as systemic viral infections in immunocompromised or young infants. 
*   **Metabolic and Genetic Diseases:** 
    *   **[[Wilson's disease]]:** An autosomal recessive disorder presenting with severe liver disease, typically as fulminant hepatic failure, or with neurological manifestations in teenagers.
    *   **Inborn Errors of Metabolism (IEM):** [[Tyrosinemia type 1|Tyrosinemia]], [[galactosemia]], and glycogen storage disease (GSD) frequently present as acute hepatic failure in the neonatal period or infancy.
    *   **Disorders of fatty acid metabolism**.
*   **Idiopathic:** Reye's syndrome is an idiopathic acute encephalitis coupled with liver failure, featuring fatty degeneration of the viscera, [[Hypoglycemia in neonate|hypoglycemia]], and [[hyperammonemia]].
*   **Systemic Syndromes:** [[Hemophagocytic lymphohistiocytosis]] (HLH) can present with liver failure, pancytopenia, coagulopathy, and encephalopathy.

**Mnemonic for Causes of Pediatric Acute Liver Failure:** **VIMP**
*   **V**iral (Hepatitis A, B, E)
*   **I**nherited/Idiopathic (Reye's syndrome, Galactosemia)
*   **M**etabolic (Wilson's disease, Tyrosinemia)
*   **P**aracetamol (Acetaminophen toxicity)

### Clinical Manifestations
The clinical picture is dominated by multi-organ failure driven by the loss of synthetic, excretory, and detoxifying functions of the liver.

*   **Neurological:** Hepatic encephalopathy ranging from altered sleep patterns and irritability to stupor, seizures, and deep coma. Cerebral oedema is a terminal complication.
*   **Coagulation:** Impaired synthesis of clotting factors leads to profound [[Clotting Factors|coagulopathy]] and bleeding diathesis.
*   **Metabolic & Biochemical:** 
    *   Hypoglycemia due to impaired glycogenolysis and gluconeogenesis.
    *   [[Metabolic acidosis]].
    *   Hypoalbuminaemia leading to generalized oedema and [[ascites]].
*   **Renal:** [[Acute renal failure]] (hepatorenal syndrome).
*   **Immunological:** High susceptibility to sepsis and opportunistic infections.

> [!warning] Diagram Alert
> Flowchart detailing the clinical progression of acute liver failure from initial hepatocellular insult to multiorgan dysfunction and encephalopathy

### Focus Topic: Acetaminophen (Paracetamol) Poisoning
Because [[Acetaminophen|acetaminophen toxicity]] is the leading toxicological cause of acute liver failure, specific clinical staging and management are highly protocolized. 

#### Pathophysiology
Toxicity usually occurs at doses >200 mg/kg. Toxicity results from the accumulation of the highly reactive metabolite N-acetyl-p-benzoquinoneimine (NAPQI). Normally detoxified by glutathione, an overdose depletes glutathione stores, allowing free NAPQI to bind to hepatic macromolecules, causing massive hepatocellular necrosis.

#### Clinical Stages of Toxicity
| Stage | Time Post-Ingestion | Clinical Characteristics |
| :--- | :--- | :--- |
| **Stage 1** | 12–24 hours | Often asymptomatic; may present with nausea and vomiting. |
| **Stage 2** | 24–48 hours | Resolution of initial symptoms; emergence of elevated liver transaminases (AST/ALT > 1000 IU/L). |
| **Stage 3** | 3–5 days | Peak transaminase elevation; onset of anorexia, nausea, vomiting, multiorgan dysfunction, and hepatic encephalopathy. |
| **Stage 4** | 4–14 days | Recovery phase with resolution of clinical symptoms and hepatic functional improvement (if survival occurs). |

#### Diagnostic Approach
*   **Blood Paracetamol Level:** Must be drawn at least 4 hours post-ingestion.
*   **Rumack-Matthew nomogram:** A single blood level plotted on this nomogram determines the risk of hepatotoxicity and guides treatment decisions. *Note: Cannot be used for multiple staggered doses or after 24 hours of ingestion.*
*   **Routine Baseline Investigations:** [[Liver function tests]] (dramatic rise in transaminases), coagulation profile (PT/INR), blood glucose, renal function tests (urea/creatinine), and [[Etiology and management of respiratory acidosis|arterial blood gas]].

#### Management
*   **Decontamination:** Gastric lavage if recognized within 4 hours of ingestion. Oral activated charcoal can be administered.
*   **Specific Antidote:** N-acetylcysteine (NAC) is the mainstay of therapy, acting as a precursor for glutathione synthesis. It should ideally be given intravenously within 8 hours of ingestion to completely prevent liver or renal damage.

### General Management of Acute Liver Failure
*   **Intensive Care:** Admission to a paediatric intensive care unit (PICU) for continuous cardiorespiratory and neurological monitoring.
*   **Metabolic Correction:** Strict correction of hypoglycemia with IV dextrose and management of acidosis and electrolyte imbalances.
*   **Liver Transplantation:** Orthotopic liver transplantation is considered early in patients dying of end-stage liver failure. 

#### King’s College Criteria for Liver Transplantation
In the setting of paracetamol-induced fulminant hepatic failure, the King's College criteria are strictly used to determine the necessity of an urgent liver transplant. Note that the absolute degree of transaminase elevation *does not* dictate the need for transplantation.

**Mnemonic for King's College Criteria:** **CRAP**
*   **C**oagulopathy (INR > 6)
*   **R**enal dysfunction ([[Kidney function tests|Creatinine]] > 3.4 mg/dL)
*   **A**cidemia (Serum pH < 7.3 after adequate fluid resuscitation)
*   **P**rofound Encephalopathy (Grade III or IV hepatic encephalopathy)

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
