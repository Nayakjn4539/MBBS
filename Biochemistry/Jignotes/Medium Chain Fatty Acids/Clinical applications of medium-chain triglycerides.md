---
status: pending
tags: []
subject: Biochemistry
topic: Medium Chain Fatty Acids
up: 435
---

# Clinical applications of medium-chain triglycerides

### Biochemical Characteristics of Medium-Chain Triglycerides (MCTs)

To understand their clinical applications, it is essential to first understand the unique biochemical handling of medium-chain triglycerides and medium-chain fatty acids (MCFAs):

*   **Structure:** Consist of [[fatty acids]] with 8 to 14 carbon atoms (e.g., lauric acid, capric acid, myristic acid).
*   **Dietary Sources:** Found abundantly in coconut oil, [[Human Milk Composition|human milk]], butter, and ghee.
*   **Digestion:** Hydrolyzed completely by MCT-specific lipase. Unlike long-chain fats, they do not require pancreatic lipase or [[bile salts]] for emulsification and micelle formation.
*   **Absorption & Transport:** Absorbed rapidly into the intestinal mucosal cells without the need for re-esterification into triacylglycerol. They bypass the lymphatic system entirely, avoiding incorporation into [[chylomicrons]]. Instead, they diffuse directly into the portal circulation bound to [[albumin]] and travel straight to the liver.
*   **Mitochondrial Entry:** MCFAs cross the inner mitochondrial membrane directly for [[beta-oxidation]] without requiring the carnitine shuttle.
*   **Tissue Utilization:** Preferentially oxidized for quick energy by peripheral cells and the liver; they are typically not stored in adipose tissue.

### Major Clinical Applications

Due to their independent absorption and oxidation pathways, MCTs act as a crucial dietary therapy in several distinct categories of disease:

#### 1. Malabsorption Syndromes
Because MCTs do not require micellerization or bile salts for intestinal absorption, they are a primary caloric fat supplement in conditions presenting with steatorrhea (fatty stools) or defective lipid absorption:
*   **Biliary Obstruction:** Conditions resulting in a lack of bile, such as gallstones or tumors of the head of the [[pancreas]].
*   **Intestinal Pathology:** [[Celiac disease]], tropical sprue, [[Crohn's disease]], or extensive surgical resection of the intestine.

#### 2. Lymphatic System Disorders
Because MCTs are absorbed directly into the portal vein rather than the lacteals, they do not contribute to lymphatic lipid overload. They are therapeutically used to manage:
*   **Chyluria:** The presence of chyle (lymph fluid) in the urine.
*   **Chylothorax:** The accumulation of lymphatic fluid in the pleural cavity. MCTs dramatically reduce the milky appearance of the fluid and improve the condition.

#### 3. Lipoprotein Transport Disorders
*   **Type I Hyperlipoproteinemia (Familial Lipoprotein Lipase Deficiency):** Characterized by a deficiency in [[lipoprotein lipase]] or apolipoprotein C-II, leading to massive accumulation of chylomicrons in the blood. Dietary treatment involves the restriction of normal fat intake and supplementation with MCTs, since they are not packaged into chylomicrons and do not require lipoprotein lipase for clearance.
*   **[[Abetalipoproteinemia]]:** A deficiency of microsomal triglyceride transfer protein (MTP) prevents the formation of chylomicrons. MCTs provide a tolerable source of lipid calories that circumvent the need for chylomicron assembly.

#### 4. Mitochondrial Transport Defects
MCTs are the preferred dietary fat source when long-chain fatty acids cannot enter the [[mitochondria]] for oxidation:
*   **Carnitine Deficiency:** A lack of carnitine prevents long-chain fatty acids from entering the mitochondrial matrix.
*   **Carnitine Palmitoyltransferase Deficiency (CPT I and II) & Carnitine-Acylcarnitine Translocase Deficiency:** Genetic defects in the carnitine shuttle machinery. Patients are fed diets supplemented with MCTs because their entry into the mitochondria is completely carnitine-independent.

### Contraindications for MCT Use

*   **Medium Chain Acyl CoA Dehydrogenase Deficiency (MCAD Deficiency):** This is a genetic defect in the beta-oxidation of medium-chain fatty acids. Providing MCTs to these patients is strictly contraindicated. Because they lack the specific dehydrogenase to oxidize MCFAs, the lipids accumulate, are shunted into omega-oxidation (producing dicarboxylic acids), and cause severe [[von Gierke Disease|fasting hypoglycemia]] and potentially [[Sudden Infant Death Syndrome]].

> [!warning] Diagram Alert
> Flowchart comparing the absorption and transport pathways of long-chain triglycerides via chylomicrons and lymphatics versus medium-chain triglycerides via the portal vein

### Mnemonic
**"MCTs bypass the L.A.B.C."**
*   **L**ymphatics (Therapeutic in chylothorax & chyluria)
*   **A**bsorption defects (Therapeutic in Celiac disease & sprue)
*   **B**ile requirements (Therapeutic in biliary obstruction)
*   **C**arnitine shuttle (Therapeutic in carnitine deficiency & CPT deficiency)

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
