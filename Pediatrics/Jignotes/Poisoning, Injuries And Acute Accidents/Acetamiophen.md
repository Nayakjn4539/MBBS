---
status: pending
tags: []
subject: Pediatrics
topic: Poisoning, Injuries And Acute Accidents
up: 553
---

# Acetamiophen

# Acetaminophen (Paracetamol) Poisoning

### Pathophysiology
[[Acetaminophen]] is a widely used analgesic and antipyretic agent, but in toxic doses, it becomes the most common cause of [[acute liver failure]].
*   **Normal Metabolism:** The drug is mostly metabolized in the liver via glucuronidation and sulfation. A small fraction is metabolized by the cytochrome P450 system into a highly reactive intermediate metabolite known as N-acetyl-p-benzoquinoneimine (NAPQI). Under normal circumstances, NAPQI is rapidly detoxified by binding to hepatic [[glutathione]].
*   **Overdose Mechanism:** In an overdose, the normal metabolic pathways are saturated, leading to excessive production of NAPQI. Hepatic glutathione stores become rapidly depleted. 
*   The free, unbound N-acetyl-p-benzoquinoneimine subsequently binds covalently to hepatic macromolecules and lipid membranes, leading to severe hepatocellular necrosis and sometimes [[acute renal failure]].

### Toxic Dose in Children
*   Acute ingestion of **> 150 to 200 mg/kg** is considered the toxic threshold in the pediatric population. 
*   Children are generally more resistant to paracetamol-induced [[Alcohol Toxicity|hepatotoxicity]] than adults, meaning doses below 150 mg/kg rarely cause toxicity unless the child has pre-existing [[Chronic Liver Disease|liver disease]] or is taking specific interacting medications.

### Clinical Manifestations
The clinical course of paracetamol toxicity is classically divided into four distinct stages based on the time elapsed since ingestion.

| Stage | Time After Ingestion | Clinical Characteristics |
| :--- | :--- | :--- |
| **Stage 1** | 12 to 24 hours | Often asymptomatic; early signs include nausea, vomiting, lethargy, and abdominal pain. |
| **Stage 2** | 24 to 48 hours | Resolution of early gastrointestinal symptoms; onset of right upper quadrant pain; initial evidence of elevated liver transaminases (AST/ALT). |
| **Stage 3** | 3 to 5 days | Peak transaminase elevation (AST/ALT can exceed 1000 IU/L); return of anorexia, nausea, and vomiting; clinical signs of multiorgan dysfunction, hepatic encephalopathy, [[Hypoglycemia in neonate\|hypoglycemia]], bleeding diathesis, and potentially [[cerebral edema]] or death. |
| **Stage 4** | 4 to 14 days | Recovery phase characterized by resolution of clinical symptoms and gradual normalization of hepatic functions. |

### Diagnosis and Monitoring
*   **Serum Acetaminophen Levels:** The cornerstone of diagnosis. Blood must be drawn **at least 4 hours post-ingestion**. Plasma concentrations measured before 4 hours cannot be accurately interpreted as peak absorption may not have occurred.
*   **Risk Assessment:** The 4-hour (or later) drug level is plotted on the Rumack-Matthew nomogram to predict the risk of hepatotoxicity and guide the administration of the antidote. The treatment line is typically drawn 25% below the standard toxicity line to allow a safety margin for errors in time estimation.
*   **Ancillary Investigations:** 
    *   [[Liver function tests]] (LFTs)
    *   [[Renal function tests]] (BUN, creatinine)
    *   Coagulation profile (Prothrombin Time / INR)
    *   Blood glucose
    *   [[Etiology and management of respiratory acidosis|Arterial blood gas]] (to assess for metabolic acidosis)

> [!warning] Diagram Alert
> rumack-matthew nomogram plotting serum acetaminophen concentration against hours after ingestion to guide n-acetylcysteine therapy

### Management and Treatment

#### 1. Gastrointestinal Decontamination
*   **[[Gastric lavage]]** may be beneficial if the patient presents within 1 to 4 hours of a massive ingestion.
*   **Activated charcoal** (dose: 1 g/kg) should be given orally if the patient presents within 1 to 4 hours. It effectively binds to unabsorbed paracetamol in the gut.

#### 2. Specific Antidote Therapy
The specific antidote for acetaminophen overdose is **N-acetylcysteine** (NAC). It acts as a glutathione precursor, replenishing depleted hepatic stores to detoxify NAPQI.
*   **Timing:** NAC is highly effective at preventing liver damage if administered within **8 hours** of ingestion. Efficacy declines progressively after this window, but it should still be given in late presentations or if the timeline is unknown.
*   **Dosage Regimens:**
    *   **Intravenous (IV) NAC Protocol:** 
        *   Loading dose: 150 mg/kg infused over 1 hour.
        *   Second dose: 50 mg/kg infused over 4 hours.
        *   Third dose: 100 mg/kg infused over 16 hours.
    *   **Oral NAC Protocol:** 
        *   Loading dose: 140 mg/kg.
        *   Maintenance: 70 mg/kg every 4 hours for a total of 17 doses.
*   **Alternative:** Oral [[methionine]] can be used if NAC is unavailable, provided it is given within 10–12 hours and the child is not vomiting.

#### 3. Indications for Liver Transplantation
Patients who progress to fulminant hepatic failure despite antidote therapy may require an urgent liver transplant. The decision is guided by the **King's College criteria** for acetaminophen toxicity.

*Mnemonic to remember King's College Criteria for Paracetamol toxicity:* **CARE**
*   **C**oagulopathy: International Normalized Ratio (INR) > 6.0
*   **A**cidemia: Serum pH < 7.3 (after adequate fluid resuscitation)
*   **R**enal dysfunction: Serum creatinine > 3.4 mg/dL
*   **E**ncephalopathy: Grade III or IV hepatic encephalopathy
*(Note: The absolute peak value of liver transaminases does not determine the need for a liver transplant).*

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
