---
status: pending
tags: []
subject: Pediatrics
topic: Hematological Disorders
up: 301
---

# Hemophilia

### Overview
Hemophilia is an inherited bleeding disorder resulting from a deficiency or defective production of specific [[clotting factors]] in the coagulation cascade. It primarily affects males due to its X-linked recessive inheritance pattern. 

### Types of Hemophilia
There are two primary forms of the disease, which are clinically indistinguishable without specialized laboratory testing:
*   **[[Hemophilia A]]**: Caused by a deficiency of [[Coagulation Cascade)|Factor VIII]]. It is the most common type, accounting for 80-85% of cases.
*   **[[Hemophilia B]]** (also known as Christmas disease): Caused by a deficiency of [[Coagulation Cascade)\|Factor IX]]. It accounts for approximately 15% of all bleeders.

*Mnemonic:*
*   **A-Eigh-t**: Hemophilia A is a deficiency of Factor VIII.
*   **Be-Nine**: Hemophilia B is a deficiency of Factor IX.

### Classification by Severity
The clinical severity of hemophilia correlates directly with the plasma concentration of the deficient coagulation factor:

| Severity | Factor Concentration | Clinical Presentation |
| :--- | :--- | :--- |
| **Severe** | < 1% (or < 1 IU/dL) | Frequent spontaneous bleeding; severe haemarthrosis and muscle haematomas from minor trauma |
| **Moderate** | 1–5% (or 1–5 IU/dL) | Bleeding usually follows mild trauma or surgery; rare spontaneous bleeding |
| **Mild** | > 5% (or > 5 IU/dL) | Bleeding typically only occurs after significant trauma or surgical procedures |

### Clinical Manifestations
Although it is rare for hemophilia to manifest severely in the first year of life before the child begins to walk, early signs can occur.
*   **Perinatal/Neonatal Period:** May present *in utero* or at birth with intracranial haemorrhage or cephalohaematoma.
*   **Infancy & Toddlerhood:** Once the child begins to walk and crawl, haemarthroses (bleeding into joints) and soft-tissue bleeds become common.
*   **Common Bleeding Sites:**
    *   **Joints:** The knee joint is most frequently affected by haemarthrosis, often after a quite minor strain. Repeated joint bleeds lead to fibrous ankylosis and chronic crippling arthropathy.
    *   **Muscle/Soft Tissue:** Deep haematomas can occur anywhere. A massive haematoma in deep spaces can threaten life by compressing vital structures like the [[trachea]] or a large artery.
    *   **Mucous Membranes:** Prolonged oozing from minor injuries like a cut lip, an erupting tooth, or following the loss of a deciduous tooth is a hallmark.
    *   **Surgical and Trauma:** Profuse bleeding following simple cuts, circumcision, or [[tonsillectomy]] if the condition is unrecognized. Head injuries carry an extraordinarily high risk of intracranial haemorrhage.

> [!warning] Diagram Alert
> illustration showing the typical sites of bleeding in hemophilia including knee hemarthrosis and deep muscle hematomas

### Diagnosis and Investigations
The diagnosis is established through a combination of screening tests and specific factor assays:
*   **Activated partial thromboplastin time (APTT):** Prolonged due to a defect in the intrinsic coagulation pathway (low levels of Factor VIII or IX).
*   **Prothrombin time (PT):** Normal.
*   **Bleeding time:** Normal, as platelet function and primary hemostasis are intact.
*   **Specific Factor Assays:** Confirmation and severity classification require measuring Factor VIII and Factor IX levels.
*   **Other Assays:** Normal [[Platelets|von Willebrand factor]] antigen (vWF:Ag) and ristocetin co-factor activity, differentiating it from [[von Willebrand disease]].
*   *Note:* A negative family history does not exclude hemophilia because the disease has a high mutation rate resulting in *de novo* cases.

### Management and Treatment
Modern management focuses on rapidly controlling acute bleeding episodes and preventing long-term complications by replacing the missing clotting factors.

#### 1. Factor Replacement Therapy
Recombinant human factor VIII and recombinant human factor IX are the mainstays of treatment, administered via intravenous injection. Recombinant products are strongly preferred to eliminate the risk of viral transmission.
*   **Hemophilia A Dosing:** 1 U/kg of Factor VIII concentrate raises the plasma level by approximately 2 IU/dL. The half-life is 8–12 hours.
*   **Hemophilia B Dosing:** 1 U/kg of Factor IX concentrate raises the plasma level by approximately 1 IU/dL. The half-life is around 24 hours.

*Target Factor Levels:*
*   *Mild haemorrhage:* Target level of 30 IU/dL.
*   *Established haemarthrosis or advanced muscle bleed:* Target level of 40–50 IU/dL.
*   *Surgery or Intracranial Haemorrhage:* Target level of 60-100 IU/dL.

#### 2. Prophylactic Therapy
Boys with severe hemophilia A and hemophilia B generally receive regular prophylactic treatment (typically thrice weekly for A, and twice weekly for B). This minimizes the frequency of bleeds and severely reduces the risk of chronic arthropathy.

#### 3. Adjunctive Therapies
*   **[[Desmopressin]] (DDAVP):** Can be used intravenously to temporarily boost factor levels in patients with mild or moderate Hemophilia A.
*   **Anti-fibrinolytics:** Agents such as [[tranexamic acid]] are highly useful adjunctive therapies to prevent clot breakdown, particularly for mucosal bleeds.

#### 4. Preventive Measures and Contraindications
*   **Vaccinations:** All children requiring regular blood products must be vaccinated against [[Hepatitis A]] and [[Hepatitis B]].
*   **Avoid Certain Medications:** Drugs with anti-platelet activity, such as [[aspirin]] and non-steroidal anti-inflammatory drugs (NSAIDs), must be strictly avoided.
*   **Avoid Certain Procedures:** Under absolutely no circumstances should intramuscular injections be given to a child with hemophilia due to the extreme risk of massive muscle haematoma.

### Complications
*   **Inhibitor Development:** About 10% of boys with Hemophilia A (and ~6% with Hemophilia B) develop alloantibodies (inhibitors) against the replaced factor, making standard replacement therapy ineffective. Recombinant Factor VIIa is often used to bypass the inhibitor and stop bleeding in these patients.
*   **[[Hemophilic Arthropathy]]:** Joint destruction and crippling from repeated haemarthroses.
*   **Transfusion-Transmitted Infections:** Historically, viral transmission (e.g., [[HIV  AIDS|HIV]], [[Hepatitis C]]) was a massive problem with plasma-derived products; this is mitigated today by using recombinant products and virucidal treatments.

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
