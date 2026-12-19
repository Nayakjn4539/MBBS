---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 245
---

# Disorders of Citric Acid Cycle

### Overview of Citric Acid Cycle Disorders

Primary genetic diseases that directly affect the enzymes of the Citric Acid Cycle (also known as the [[Citric Acid Cycle|Krebs cycle]] or [[Citric Acid Cycle\|TCA cycle]]) are exceptionally rare. Because this pathway is an absolutely vital amphibolic pathway central to [[cellular metabolism]] and [[Glycogen Storage\|energy production]], serious genetic defects in any of its enzymes are generally incompatible with life and are lethal to the embryo. 

However, there are a few rare genetic mutations that survive to presentation, as well as several acquired toxicities and secondary metabolic derangements that target specific TCA cycle enzymes, leading to severe clinical consequences. 

### Genetic Disorders of the TCA Cycle

*   **Fumarase Deficiency:** An extremely rare inborn error of metabolism caused by a genetic mutation affecting the enzyme fumarase. It manifests clinically as severe, progressive encephalopathy in affected children.
*   **Succinate Dehydrogenase Mutations:** The enzyme succinate dehydrogenase functions both in the TCA cycle and as [[Complex II]] of the [[electron transport chain]]. Single nucleotide changes in the gene encoding this enzyme are strongly associated with the development of midgut carcinoid tumors.
*   **Mitochondrial Myopathies:** Certain rare genetic defects result in generalized mitochondrial dysfunction. Patients typically present with early morning muscle weakness and easy fatigability in specific muscle groups. Muscle biopsies often reveal abnormal or excessive numbers of [[mitochondria]].

### Toxic Inhibitors (Acquired Disorders)

Various environmental toxins and poisons exert their lethal effects by directly inhibiting specific enzymes of the TCA cycle:

*   **Fluoroacetate Poisoning:**
    *   **Source:** Fluoroacetate is found in certain poisonous plants (which can be fatal to grazing animals), as well as in some pesticides, industrial chemicals, and anticancer agents.
    *   **Mechanism:** Inside the body, fluoroacetate is metabolically activated to fluoroacetyl-CoA. This compound then condenses with [[oxaloacetate]] to form the highly toxic metabolite **fluorocitrate**. 
    *   **Effect:** Fluorocitrate acts as a potent inhibitor of the enzyme **aconitase**. This halts the cycle entirely, causing a massive intracellular accumulation of [[citrate]].
*   **Arsenite Poisoning:** 
    *   **Mechanism:** Arsenite acts by binding to lipoic acid, which directly inhibits the **[[alpha-ketoglutarate dehydrogenase]]** complex, thereby stopping the flow of the cycle.

### Secondary Conditions Impairing the TCA Cycle

Several systemic metabolic derangements indirectly shut down or severely impair the TCA cycle:

*   **[[Hyperammonemia]]:**
    *   Commonly seen in advanced [[Chronic Liver Disease|liver disease]] or genetic urea cycle disorders.
    *   Excess [[ammonia]] rapidly drives the conversion of **alpha-ketoglutarate** into glutamate (catalyzed by glutamate dehydrogenase) and subsequently into [[glutamine]] (catalyzed by glutamine synthetase).
    *   **Consequence:** This aggressively drains alpha-ketoglutarate out of the TCA cycle, severely reducing ATP generation in the brain. The profound energy deficit leads to loss of consciousness, convulsions, hepatic coma, and potentially death.
*   **[[Vitamin B1|Thiamine Deficiency]] (e.g., in Chronic Alcoholism):**
    *   Thiamine (Vitamin B1) is required to synthesize thiamine pyrophosphate (TPP), a crucial coenzyme for the **alpha-ketoglutarate dehydrogenase** complex.
    *   **Consequence:** A deficiency drastically impairs TCA cycle function and energy production, which contributes to metabolic shifts and profound neurological symptoms.
*   **[[Influenza|Reye's Syndrome]]:**
    *   Triggered by the administration of [[aspirin]] during a viral infection.
    *   Causes severe damage to mitochondria, impeding pathways intricately linked to both the TCA cycle and the [[Urea Cycle|urea cycle]], ultimately resulting in hepatic coma.

> [!warning] Diagram Alert
> Flowchart illustrating the TCA cycle with specific markers indicating the sites of inhibition by fluorocitrate (at aconitase), arsenite (at alpha-ketoglutarate dehydrogenase), and the rapid draining of the intermediate alpha-ketoglutarate by excess ammonia

### Summary Table: TCA Cycle Defects and Inhibitors

| Affected Enzyme | Cause / Pathogenesis | Clinical / Biochemical Consequence |
| :--- | :--- | :--- |
| **Fumarase** | Genetic mutation | Progressive encephalopathy |
| **Succinate Dehydrogenase** | Genetic mutation | Midgut carcinoid tumors |
| **Aconitase** | Inhibition by fluorocitrate (from fluoroacetate) | Massive accumulation of citrate; severe toxicity |
| **Alpha-ketoglutarate dehydrogenase** | Arsenite poisoning | Halt of TCA cycle; decreased [[Adenosine Triphosphate\|ATP]] |
| **Alpha-ketoglutarate dehydrogenase** | Thiamine deficiency | Decreased energy production; neurological symptoms |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
