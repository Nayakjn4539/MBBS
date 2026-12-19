---
status: pending
tags: []
subject: Biochemistry
topic: Energy Metabolism And Nutrition
up: 701
---

# Ketogenic Diet

### Ketogenic Diet and Energy Metabolism

A ketogenic diet (commonly referred to as the Atkins diet or very low-carbohydrate ketogenic diet) is a weight-loss protocol characterized by an extremely low carbohydrate intake combined with moderate to high fat and protein consumption. 

While a normal desirable carbohydrate intake is 100-120 g per day, the initial phase of the Atkins diet strictly limits carbohydrates to less than 20 g to 50 g per day, which represents less than 10% of a standard 2000 kcal/day diet. Unlimited consumption of dietary fat and [[Protein|protein]] is typically permitted, which effectively reduces appetite and lowers overall food intake.

#### Metabolic Alterations in the Liver and Peripheral Tissues
The near-complete lack of dietary carbohydrates fundamentally shifts the body's energy pathways, forcing the liver to remain predominantly glucogenic and ketogenic even during the fed state. 

*   **Insulin and Glucose Dynamics:** Following meals, the secretion of [[insulin]] and the increment in [[Blood glucose homeostasis|blood glucose]] are significantly lower than normal. 
*   **Amino Acid Utilization:** [[Amino acids]] ingested in excess of what is required for protein synthesis are converted into liver glycogen, blood glucose, and [[ketone bodies]]. The primary substrates for [[gluconeogenesis]] are glucogenic amino acids. 
*   **ATP Production:** [[Fatty acids]] that are delivered to the liver via chylomicron remnants are primarily converted into ketone bodies to provide the [[Adenosine Triphosphate|ATP]] needed to drive gluconeogenesis. 
*   **State of Ketosis:** Because glucose oxidation is heavily suppressed and fat catabolism is accelerated, the body enters a state of [[ketosis]]. 
*   **Peripheral Tissue Adaptation:** Peripheral tissues utilize the excess ketone bodies (such as acetoacetate and beta-hydroxybutyrate) for their energy needs. This peripheral utilization largely balances the hepatic production of ketone bodies, preventing a dangerous drop in blood pH. 
*   **Brain Adaptation:** During [[starvation]] or profound carbohydrate restriction, the brain adapts to use acetoacetate and beta-hydroxybutyrate as its predominant fuel. This adaptation drastically reduces the physiological need to synthesize [[glucose]] from amino acids, thereby sparing precious muscle protein and reducing [[Kwashiorkor|muscle wasting]].

> [!warning] Diagram Alert
> metabolic interrelationships between the liver adipose tissue and peripheral tissues during a low carbohydrate ketogenic diet

#### Clinical Outcomes and Lipid Profile Modifications
Clinical trials comparing high-fat/low-carbohydrate diets against isocaloric high-carbohydrate/low-fat diets have yielded interesting metabolic and weight-loss outcomes. 

*   **Weight Loss:** Weight loss is typically more rapid on a high-fat/low-carbohydrate diet in short-term studies. However, over long-term periods (e.g., 6 to 12 months), the extent of weight loss, dietary compliance, and the tendency to regain weight are generally similar to conventional low-calorie diets. 
*   **Triglycerides and VLDL:** The diet leads to a marked decrease in blood triacylglycerol levels and improves [[Very low density Lipoprotein|VLDL]] levels better than low-fat diets. 
*   **Cholesterol Levels:** Surprisingly, despite the high fat content, this diet does not increase blood cholesterol or [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] levels. 
*   **HDL Enhancements:** The diet improves [[High Density Lipoprotein|HDL cholesterol]] levels and achieves a better (lower) ratio of total cholesterol to HDL cholesterol compared to low-fat diets (e.g., a 20% reduction in the ratio for the high-fat group versus a 12% reduction for the high-carbohydrate group). 

While some researchers conclude that the high-fat/low-carbohydrate diet is safe for long-term human consumption and provides metabolic benefits, the long-term use of the Atkins diet remains a topic of controversy.

#### Comparison of Metabolic States

| Feature | Standard High-Carbohydrate Diet | Low-Carbohydrate Ketogenic Diet |
| :--- | :--- | :--- |
| **Carbohydrate Intake** | 100 - 120 g/day | < 20 to 50 g/day |
| **Insulin Secretion** | High post-prandial peaks | Less than normal |
| **Hepatic Metabolism (Fed State)**| Glycogenic & Lipogenic | Glucogenic & Ketogenic |
| **Primary Brain Fuel** | Glucose | Ketone bodies |
| **Triacylglycerol Levels** | Normal to High | Markedly decreased |

*Mnemonic to remember the lipid panel changes on a ketogenic diet:*
Remember **"L-V-H"**: 
*   **L**DL is unchanged/safe.
*   **V**LDL (and triglycerides) goes *down*.
*   **H**DL goes *up*.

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
