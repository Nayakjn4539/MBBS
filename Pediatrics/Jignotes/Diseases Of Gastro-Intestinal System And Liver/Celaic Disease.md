---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 273
---

# Celaic Disease

### Definition and Etiology
[[Celiac disease]] (also known as gluten-sensitive enteropathy) is an autoimmune-mediated chronic inflammatory small-bowel enteropathy. 
*   **Trigger**: Intolerance to gluten, specifically the gliadin fraction, found in certain grains.
*   **Genetics**: There is a very strong genetic susceptibility. It is strongly associated with the HLA-DQ2 and HLA-DQ8 heterodimers located on chromosome 6p21. 
*   **Prevalence**: Affects between 1 in 300 and 1 in 1000 people. 

**Mnemonic for offending grains in Celiac Disease**:
**BROW**
*   **B**arley
*   **R**ye
*   **O**ats (May be tolerated later by some, but usually excluded initially due to cross-contamination or similar proteins)
*   **W**heat

### Classification of Clinical Presentations
Celiac disease can be broadly classified based on its clinical presentation into four types:
1.  **Typical (Classical)**: The commonest presentation in young children, characterized by prominent gastrointestinal symptoms and malabsorption.
2.  **Atypical**: Minimal abdominal signs or symptoms, but marked by extra-intestinal clinical features (e.g., [[dermatitis herpetiformis]]).
3.  **Silent**: Patients are asymptomatic but have positive serology and diagnostic biopsy findings (often detected during screening of high-risk populations).
4.  **Latent**: Individuals are HLA-susceptible and may have positive serology, but the small bowel biopsy is not diagnostic.

### Clinical Features
Symptoms usually present at any time after the introduction of complementary feeds containing gluten (typically between 6 to 18 months of age).
*   **Gastrointestinal Symptoms**:
    *   Chronic [[Epidemiology & control of acute diarrheal disease|diarrhea]] which is classically pale, fatty, bulky, offensive, and 'porridge-like' ([[Bile Salts\|steatorrhea]]).
    *   Watery diarrhea may occur; some infants may present with early vomiting or [[constipation]].
    *   Gross abdominal distension due to poor musculature, altered peristalsis, and gas accumulation.
    *   Recurrent [[Chronic abdominal pain|abdominal pain]] and flatulence.
*   **Systemic and Nutritional Symptoms**:
    *   Failure-to-thrive, significant anorexia, and poor weight gain.
    *   Severe buttock-wasting and muscle wasting (presenting as the characteristic **"coeliac profile"** with a distended abdomen and thin extremities).
    *   Fractious, miserable, and irritable behavior.
    *   [[Short stature]] and delayed puberty in older children and adolescents.
    *   Iron deficiency anaemia (often refractory to oral iron), diminished absorption of [[Folic Acid|folic acid]], and occasionally decreased serum B12.
    *   Hypoproteinaemia leading to edema.
    *   Hypoprothrombinaemia (Vitamin K deficiency) causing easy bleeding.
    *   [[Rickets]] (Vitamin D deficiency) is rare initially due to lack of growth but can manifest once treatment begins and active growth resumes.
*   **Severe Presentation**: **Coeliac crisis** (rare but life-threatening)—profuse diarrhea leading to severe dehydration, metabolic acidosis, and [[shock]].

### Associated Conditions
Children with celiac disease have a higher incidence of coexisting autoimmune and genetic disorders:
*   [[Type 1 diabetes mellitus]]
*   Autoimmune thyroid disease
*   Dermatitis herpetiformis (intensely pruritic papulovesicular rash)
*   [[Down syndrome]]

### Investigations and Diagnosis
*Crucial Rule*: All diagnostic testing (serology and biopsy) must be performed while the child is strictly on a **gluten-containing diet**. A therapeutic trial of a gluten-free diet without prior definitive testing is dangerous and strongly discouraged.

**1. Serological Screening:**
*   First step: Check total serum IgA levels to rule out [[IgA deficiency]] (which would cause false-negative IgA-based tests).
*   **IgA anti-tissue transglutaminase** (**IgA anti-TTG**): The preferred, highly sensitive and specific first-line screening test.
*   **Anti-endomysial antibodies** (**IgA EMA**): Highly specific.
*   **Antigliadin antibodies** (**AGA**).
*   *Note*: If the patient has IgA deficiency, IgG-based tests (**IgG anti-TTG** and **IgG EMA**) must be utilized.

**2. Non-Biopsy Diagnostic Criteria (ESPGHAN Guidelines):**
Diagnosis can be made *without* a biopsy if all the following are met:
*   Typical clinical presentation.
*   Strongly positive coeliac screen: IgA anti-TTG levels >10 times the upper normal limit.
*   Positive IgA EMA.
*   Positive genetic testing for HLA-DQ2 or HLA-DQ8.
*   Clinical and biochemical response to a gluten-free diet.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic algorithm for celiac disease based on serology (IgA anti-TTG titers) and the decision tree for proceeding to small bowel biopsy versus non-biopsy diagnosis

**3. Histopathology (The Gold Standard):**
If the clinical picture is less clear or serology titers are <10 times the upper limit, an **upper gastrointestinal endoscopy** with a **small bowel biopsy** (jejunal biopsy) is required.
*   **Microscopic Findings**:
    *   Total villous atrophy or subtotal villous atrophy (flat mucosa devoid of normal finger-like villi).
    *   Increased intraepithelial [[lymphocytes]] in the lamina propria and epithelium.
    *   Crypt hyperplasia (elongated crypts).

**4. Supportive Laboratory Findings:**
*   Complete blood count (microcytic hypochromic red cells, low hemoglobin).
*   Stool examination shows high stool fat (+ + +) without blood.
*   Elevated ESR/CRP is generally *not* a feature unless an alternate inflammatory process is present.

### Management
*   **Dietary Therapy**: The cornerstone of treatment is a strict, lifelong **gluten-free diet**.
    *   Complete exclusion of all wheat, rye, and barley.
    *   Oats are usually excluded initially but may be tolerated later.
    *   Consultation with a paediatric dietitian is essential.
    *   Use of commercially available gluten-free staples and support groups (e.g., Coeliac Society).
*   **Nutritional Replenishment**:
    *   Supplementation of [[iron]], folic acid, [[calcium]], and [[Vitamin D]].
*   **Monitoring**: Regular plotting of height and weight on growth charts, and monitoring of serological titers to assess dietary compliance.

### Complications of Non-Compliance
Failure to strictly adhere to a gluten-free diet places the patient at high risk for severe long-term sequelae:
*   Chronic malabsorption and profound growth stunting.
*   [[Osteoporosis]] and increased fracture risk.
*   Female infertility.
*   Malignancies: High risk for small bowel lymphoma and gastrointestinal carcinoma in adulthood.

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
