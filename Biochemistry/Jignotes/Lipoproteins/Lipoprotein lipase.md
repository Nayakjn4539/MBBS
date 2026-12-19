---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 402
---

# Lipoprotein lipase

### Lipoprotein Lipase (LPL)

Lipoprotein lipase (LPL) is an essential extracellular enzyme tasked with the degradation of [[triacylglycerols]] (TAG) found in circulating lipid-rich lipoproteins. It acts as a major gatekeeper for tissue lipid uptake and energy distribution.

#### Location and Anchorage
*   **Site of Action:** LPL is not normally free-floating in the blood. It is an extracellular enzyme anchored to the luminal walls of blood capillaries. 
*   **Anchoring Mechanism:** It binds to the [[Mechanisms maintining Fluidity of Blood|endothelium]] via negatively charged proteoglycan chains of heparan sulfate.
*   **Tissue Distribution:** High concentrations of LPL are found in the capillaries of adipose tissue, [[cardiac muscle]], skeletal muscle, the lactating mammary gland, [[lung]], [[spleen]], and renal medulla. 
*   **Important Exception:** Adult liver tissue does not express active LPL. Instead, the liver utilizes its own analog called hepatic lipase.

#### Mechanism of Action
1.  **Target Lipoproteins:** LPL primarily acts on TAG-rich lipoproteins, specifically [[chylomicrons]] (carrying exogenous/dietary lipids) and very-low-density lipoproteins (VLDL) (carrying endogenous lipids).
2.  **Hydrolysis:** LPL hydrolyzes the core triacylglycerols of these lipoproteins into diacylglycerol, then monoacylglycerol, ultimately yielding [[free fatty acids]] (FFA) and [[glycerol]].
3.  **Remnant Formation:** By stripping TAG from the lipid core, LPL transforms chylomicrons into smaller, cholesterol-enriched chylomicron remnants, and VLDL into [[intermediate-density lipoproteins]] (IDL).

#### Fates of the Hydrolytic Products
*   **Free Fatty Acids (FFA):** The released fatty acids are taken up by adjacent tissues. In muscle cells (cardiac and skeletal), they are oxidized to generate energy (ATP). In adipose tissue, they are re-esterified into TAG for long-term storage.
*   **Glycerol:** Because peripheral tissues like adipose lack glycerol kinase, the released glycerol is transported through the blood to the liver where it enters [[glycolysis]], [[gluconeogenesis]], or lipid synthesis.

> [!warning] Diagram Alert
> Flowchart illustrating the action of Lipoprotein Lipase on a Chylomicron or VLDL particle, showing Apo C-II binding, hydrolysis of the TAG core, and the release of free fatty acids into adipocytes/myocytes and glycerol into the blood

#### Regulation of Activity: Activators and Inhibitors
The functionality of LPL relies heavily on the presence of specific cofactors and is modulated by different apolipoproteins transferred from [[high-density lipoproteins]] (HDL).

| Factor | Effect on LPL | Notes |
| :--- | :--- | :--- |
| **[[Apolipoproteins\|Apolipoprotein C-II]] (Apo C-II)** | **Activator** | Essential protein co-enzyme. Must be acquired by chylomicrons/VLDL from HDL to activate LPL. |
| **[[Phospholipids]]** | **Activator** | Required as a structural cofactor for enzymatic action. |
| **[[Heparin]]** | **Releaser** | IV injection of heparin causes LPL to detach from its heparan sulfate binding sites into the blood, rapidly clearing lipemic plasma (hence its historical name: **clearing factor**). |
| **Apolipoprotein C-III (Apo C-III)** | **Inhibitor** | Directly inhibits the action of LPL, acting as a functional antagonist to Apo C-II. |
| **Apolipoprotein A-II** | **Inhibitor** | Also shown to have an inhibitory effect on LPL activity. |

> *Mnemonic to remember Apo C regulation:* 
> **C-II** **S**timulates, **C-III** **S**tops!

#### Tissue-Specific Nutritional and Hormonal Regulation
LPL is dynamically regulated by the body's nutritional state, ensuring lipids are directed to the tissues that need them most at any given time.

*   **Fed State (High Insulin):** Elevated [[insulin]] levels up-regulate LPL synthesis and its translocation to the capillary endothelium specifically in **adipose tissue**, while suppressing it in muscle. This directs dietary fatty acids toward fat storage.
*   **Fasting State (Low Insulin/High Glucagon):** LPL synthesis drops in adipose tissue but significantly increases in **cardiac muscle** and **skeletal muscle**. This ensures muscles have fatty acids to burn for energy when glucose is scarce.
*   **Cardiac Muscle LPL Affinity:** The LPL found in the heart has a much lower Km (higher affinity) for TAG than adipose LPL. This ensures the heart can efficiently extract fatty acids from lipoproteins even when blood TAG levels are low (e.g., during starvation).
*   **Lactating Mammary Gland:** During lactation, LPL is highly upregulated here to siphon circulating lipids for milk fat synthesis.

#### Clinical Significance: LPL Deficiency
A severe genetic defect in the LPL enzyme or its required cofactor, apolipoprotein C-II, leads to a prominent lipid disorder.

*   **Disease Name:** **Type I Hyperlipoproteinemia** (also known as **Familial chylomicronemia syndrome**).
*   **Pathophysiology:** Without functional LPL, the body cannot clear TAG-rich lipoproteins. This causes a massive, dangerous accumulation of chylomicrons in the plasma, even when the patient is fasting.
*   **Clinical Presentation:**
    *   Severe **hypertriacylglycerolemia** (TAG levels often >1,000 mg/dL).
    *   Lactescent (milky-white) plasma.
    *   High risk for life-threatening **[[acute pancreatitis]]**.
    *   Appearance of **eruptive xanthomas** (yellowish skin lesions) and **[[Chronic Liver Disease|hepatosplenomegaly]]**.
*   **Treatment:** Strict restriction of dietary fat intake, often supplemented with medium-chain triglycerides (which bypass chylomicron formation). Novel gene therapies (e.g., Alipogene tiparvovec) have also been explored.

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
