---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Liver
up: 319
---

# Primary Biliary Cholangitis (Formerly Primary Biliary Cirrhosis)

**Primary Biliary Cholangitis (PBC)** is a chronic, progressive, autoimmune cholestatic liver disease characterized by the destruction of small, intralobular bile ducts. The terminology changed from "cirrhosis" to "cholangitis" to reflect that cirrhosis is a late-stage complication, not an early feature.

### Etiology and Pathophysiology
*   **Autoimmune basis:** T-lymphocyte-mediated attack on the bile duct epithelial cells (cholangiocytes).
*   **Pathology:** Chronic non-suppurative destructive cholangitis.
*   **Progression:** Inflammation leads to ductopenia (loss of bile ducts) $\rightarrow$ cholestasis (retention of toxic bile acids) $\rightarrow$ hepatic fibrosis $\rightarrow$ micronodular cirrhosis $\rightarrow$ liver failure.

### Epidemiology
*   **Gender:** Strong female preponderance (Female to Male ratio is approx **9:1**).
*   **Age:** Typically presents in middle age (40–60 years).
*   **Associations:** Often co-exists with other autoimmune disorders:
    *   Sjogren's syndrome (dry eyes/mouth)
    *   [[Hashimoto Thyroiditis|Autoimmune thyroiditis]] (Hashimoto's)
    *   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]
    *   [[Systemic sclerosis]] (CREST syndrome)
    *   [[Celiac disease]]

### Clinical Features
Many patients are asymptomatic at diagnosis, identified incidentally through abnormal liver chemistry (elevated [[alkaline phosphatase]]).

| Symptom Category | Features |
| :--- | :--- |
| **Systemic** | **Fatigue** (Most common symptom, often disproportionate to disease severity)<br>Lethargy |
| **Cholestatic** | **Pruritus** (Itching): Can be debilitating; often precedes jaundice; worse at night<br>[[Jaundice]] (indicates advanced disease)<br>Dark urine, pale stools |
| **Cutaneous Signs** | [[High Density Lipoprotein\|Xanthelasma]] (around eyes)<br>Xanthomata (skin nodules due to hyperlipidemia)<br>Skin hyperpigmentation (due to melanin deposition)<br>Excoriations (scratch marks) |
| **Signs of Advanced Disease** | Hepatosplenomegaly<br>[[Ascites]]<br>[[Rheumatic Fever\|Palmar erythema]]<br>Spider naevi<br>[[Oesophageal Ulcers and Varicosities#Oesophageal Varices\|Oesophageal varices]] (portal hypertension) |

> [!warning] Diagram Alert
> Illustration of a middle-aged woman showing xanthelasma around the eyes, scratch marks on arms due to pruritus, and mild jaundice

### Investigations

#### 1. Serology (Hallmark)
*   **Antimitochondrial Antibody (AMA):** Positive in **90–95%** of cases. Highly specific (M2 subtype).
*   **Immunoglobulins:** Elevated serum [[IgM]].
*   **Autoantibodies:** ANA (Antinuclear antibody) may be present.

#### 2. Liver Function Tests (LFTs)
*   **Cholestatic pattern:** Marked elevation of alkaline phosphatase (ALP) and [[gamma-glutamyl transferase]] (GGT).
*   **Transaminases:** ALT and AST are usually normal or mildly elevated.
*   **Bilirubin:** Normal in early stages; elevation is a marker of poor prognosis.

#### 3. Imaging
*   **Ultrasound Abdomen:** Usually normal biliary tree; performed to exclude extrahepatic biliary obstruction (e.g., stones, tumors).
*   **Fibroscan (Transient Elastography):** To assess the degree of liver fibrosis.

#### 4. Liver Biopsy
Not strictly necessary if cholestatic LFTs and AMA are present, but useful for staging or if AMA is negative.
*   **Histology:**
    *   Florid duct lesion (granulomatous destruction of bile ducts).
    *   Ductopenia.
    *   Interface hepatitis.
    *   Staged I-IV (IV being cirrhosis).

### Complications
*   **Malabsorption:** Due to lack of bile acids in the gut.
    *   [[Bile Salts|Steatorrhea]] (fatty stools).
    *   Deficiency of fat-soluble vitamins ([[Vitamin A]], [[Vitamin D]], [[Vitamin E]], [[Vitamin K]]).
*   **Metabolic Bone Disease:** [[Osteoporosis]] and [[Osteomalacia]].
*   **Hyperlipidemia:** Cholesterol levels are often very high (but paradoxically not associated with increased cardiovascular risk).
*   **[[Portal Hypertension]]:** Can develop before frank cirrhosis (presinusoidal hypertension).
*   **[[Hepatocellular Carcinoma]]:** Increased risk in cirrhotic stage.

### Treatment and Management

#### Specific Therapy
*   **Ursodeoxycholic Acid (UDCA):**
    *   First-line therapy.
    *   Mechanism: Hydrophilic bile acid that displaces toxic hydrophobic bile acids and protects cholangiocytes.
    *   Improves biochemical markers and delays progression to cirrhosis and transplantation.
*   **[[Obeticholic Acid]]:** Second-line agent for non-responders to UDCA.

#### Symptomatic Management
| Symptom | Management Options |
| :--- | :--- |
| **Pruritus** | **[[Cholestyramine]]** (bile acid sequestrant)<br>[[Rifampicin]]<br>[[Naltrexone]] (opioid antagonist)<br>Plasmapheresis (for refractory cases) |
| **Dry Eyes/Mouth** | Artificial tears, saliva substitutes |
| **Osteoporosis** | Calcium and Vitamin D supplementation<br>[[Bisphosphonates]] |
| **Vitamin Deficiency** | Parenteral replacement of Vitamins A, D, E, K |

#### Surgical Management
*   **Liver Transplantation:**
    *   The only curative treatment for end-stage liver disease.
    *   **Indications:**
        *   Serum [[Bilirubin]] > 6 mg/dL (100 µmol/L).
        *   Intractable, debilitating pruritus.
        *   Decompensated cirrhosis (ascites, encephalopathy, variceal bleed).
        *   Severe metabolic bone disease.
    *   **Prognosis:** Excellent post-transplant survival, though recurrence in the graft can occur.

---
### Mnemonic: The **5 M's** of PBC
1.  **M**iddle-aged women
2.  **M**itochondrial antibody (AMA positive)
3.  **M** acrophage-mediated granulomas (histology)
4.  **M**alabsorption (Fat soluble vitamins)
5.  **M**edicine: Ursodeoxycholic acid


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
