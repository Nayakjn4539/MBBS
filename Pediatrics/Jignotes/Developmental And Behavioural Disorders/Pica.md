---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 33
---

# Pica

**Definition and Diagnostic Criteria**
Pica is defined as the persistent ingestion of non-nutritive, non-food substances (such as plaster, charcoal, paint, dirt, and soil) for a duration of **at least 1 month**. 
*   **Developmental Appropriateness**: The behavior must be inappropriate for the child's developmental level. Normal mouthing and exploratory behavior of objects is considered developmentally appropriate in infants and toddlers up to **2 years of age**; therefore, pica is generally not diagnosed before this age.
*   **Demographics**: It is most commonly observed in children less than 5 years of age. 
*   **Cultural Context**: The eating behavior must not be part of a culturally supported or socially normative practice.

### **Etiology and Risk Factors**
The exact pathogenesis is multifactorial, commonly involving a mix of nutritional, environmental, and psychiatric elements:
*   **Nutritional Deficiencies**: There is a strong, well-documented association between pica and underlying [[Immunization during illness#Malnutrition|malnutrition]], most notably [[Iron Deficiency Anemia|iron deficiency]].
*   **Psychosocial Stressors**: Often linked to poor socioeconomic status and severe environmental stressors such as maternal deprivation, parental neglect, and child abuse.
*   **Developmental & Behavioral Conditions**: Children with developmental delay, underlying [[Somatotropes|intellectual disability]], or concomitant behavioral disorders have a markedly increased predisposition.

### **Complications**
The ingestion of non-nutritive substances exposes the child to significant environmental and biological hazards:
*   **[[Lead Poisoning]]**: Ingestion of old paint chips, plaster, or contaminated soil puts the child at a high risk for lead toxicity. A history of pica is a highly valuable clinical clue for diagnosing underlying lead encephalopathy or chronic lead poisoning.
*   **Parasitic Infestations**: Ingesting soil or dirt (geophagia) significantly increases the risk of acquiring intestinal helminthic infections and other parasites.

### **Clinical Evaluation and Management**
A multidisciplinary approach is required to address both the medical complications and the underlying behavioral/psychosocial triggers.

**1. Investigations**
*   **Toxicity Screening**: Mandatory screening for lead poisoning (blood lead levels) in children exhibiting this behavior.
*   **Nutritional Profiling**: Complete blood count and iron studies to rule out iron deficiency anemia.
*   **Stool Analysis**: Evaluate for ova and parasites to rule out secondary parasitic infestations.

**2. Treatment Strategies**
*   **Behavior Modification**: The cornerstone of psychological management to redirect the child and extinguish the ingestion habit.
*   **Environmental & Psychosocial Intervention**: Alleviating psychosocial stress, improving the home environment, and addressing any underlying parental neglect or abuse.
*   **Medical Therapy**:
    *   **Iron Supplementation**: Administered to correct identified iron deficiency, which often leads to the cessation of the pica behavior.
    *   **Deworming**: Empirical or targeted administration of anthelminthic drugs to treat associated parasitic infections.

> [!warning] Diagram Alert
> Algorithm for the clinical evaluation and multidisciplinary management of a child presenting with pica, detailing nutritional screening, toxicology, and psychosocial interventions

### **Mnemonic for PICA Associations**
To easily recall the major associations and risks of this disorder, use the mnemonic **PICA**:
*   **P** - **P**arasitic infestations / **P**sychosocial stress
*   **I** - **I**ron deficiency 
*   **C** - **C**hildhood (< 5 years) / **C**ognitive delay
*   **A** - **A**buse & Neglect / **A**bnormal behavior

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
