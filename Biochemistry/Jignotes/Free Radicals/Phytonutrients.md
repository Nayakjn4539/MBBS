---
status: pending
tags: []
subject: Biochemistry
topic: Free Radicals
up: 658
---

# Phytonutrients

### Overview of Phytonutrients as Antioxidants

Phytonutrients (phytochemicals) are naturally occurring bioactive compounds in plants that provide significant health benefits, primarily functioning as potent [[antioxidants]]. In the human body, they scavenge free radicals and [[reactive oxygen species]] (ROS), thereby mitigating [[oxidative stress]] and preventing [[lipid peroxidation]], DNA damage, and protein oxidation. 

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of phytonutrients neutralizing reactive oxygen species (ROS) and preventing lipid peroxidation and DNA damage in a cell.

### Major Classes of Phytonutrients

Phytonutrients are categorized based on their chemical structure. The most clinically relevant classes in the context of antioxidant defense are flavonoids, non-flavonoid polyphenols, and carotenoids. 

#### 1. Flavonoids (Bioflavonoids)
Over 5000 naturally occurring flavonoids exist. They possess anti-allergic, anti-inflammatory, antimicrobial, and anti-cancer properties. A key biochemical function of flavonoids is the protection of [[Low-Density Lipoproteins|low-density lipoprotein]] (LDL) from oxidation, playing a critical role in preventing [[atherosclerosis]].

*   **Catechins:** Found abundantly in green tea and strawberries.
*   **Quercetin:** A flavonol widely present in onions, beans, green tea, and red wine.
*   **Kaempferol:** Found in apples and Brussels sprouts. 
*   **[[Rutin]]:** A glycoside of quercetin. It specifically inhibits [[Platelets|platelet aggregation]] and strengthens capillaries. It is often utilized clinically in the management of bleeding disorders and athletic injuries.
*   **Hesperidin and Tangeritin:** Citrus bioflavonoids derived from lemons and oranges. 

#### 2. Non-Flavonoid Polyphenols
Dietary [[polyphenols]] have remarkable antiapoptotic, anti-aging, anticarcinogenic, and anti-atherosclerotic effects. 
*   **Resveratrol:** Present in grapes and red wine. Specifically known to prevent cerebral ischemia-induced neuronal damage and exerts powerful cardiovascular protective effects.
*   **Curcuminoids:** The active compounds in turmeric (curcumin). Highly lipophilic and recognized for strong anti-inflammatory and free radical scavenging capabilities. 
*   **Ellagic acid:** Sourced from berries, walnuts, and pomegranates.
*   **Proanthocyanidins:** Highly concentrated in grape seeds; known to modulate cytokine expression and prevent low-grade inflammation.

#### 3. Carotenoids
Carotenoids are lipid-soluble pigments that serve as powerful radical-trapping antioxidants in cell membranes and plasma lipoproteins. 
*   **Beta-carotene:** A provitamin A compound found in carrots, papaya, and leafy greens. It quenches singlet oxygen and neutralizes free radicals. 
*   **Lycopene:** Found in tomatoes and watermelon. Clinically significant for its protective role against prostate cancer.
*   **Lutein and Zeaxanthin:** Found in corn, green peas, green leafy vegetables, and egg yolks. They are highly concentrated in the human retina and protect against age-related macular degeneration.

### Clinical Significance and Mechanisms

| Phytonutrient | Primary Source | Major Clinical/Biochemical Significance |
| :--- | :--- | :--- |
| **Lycopene** | Tomatoes, watermelon | Reduces the risk of prostate cancer. |
| **Lutein & Zeaxanthin** | Green leafy vegetables, corn, egg yolk | Protects against macular degeneration and cataract formation. |
| **Resveratrol** | Grapes, red wine | Cardioprotective, prevents brain damage from cerebral ischemia. |
| **Rutin** | Citrus fruits | Inhibits platelet aggregation, strengthens capillaries (used in bleeding). |
| **Curcuminoids** | Turmeric | Strong anti-inflammatory and antioxidant activity. |
| **Proanthocyanidins** | Grape seeds | Modulates cytokine expression, reduces systemic inflammation. |
| **Hesperidin** | Citrus fruits | Protects low-density lipoprotein (LDL) from oxidative damage. |

### The Antioxidant Paradox (Pro-oxidant Activity)
While phytonutrients are essential antioxidants, they can paradoxically act as pro-oxidants under specific conditions (e.g., high concentrations, the presence of transition metals like $Cu^{2+}$ or $Fe^{2+}$, or high partial pressures of oxygen). 
*   **Beta-carotene:** Under conditions of low $O_2$ tension (most normal tissues), it acts as a radical-trapping antioxidant. However, under high $O_2$ partial pressure (such as in the lungs), it can become an autocatalytic pro-oxidant. 

### Mnemonic for Important Phytonutrients

To remember the major phytonutrients and their sources, use the mnemonic **"CHLQ-R"** (pronounced "Color"):
*   **C** - **Curcuminoids** (Turmeric)
*   **H** - **Hesperidin** (Citrus fruits)
*   **L** - **Lycopene** & **Lutein** (Tomatoes & Leafy greens)
*   **Q** - **Quercetin** (Onions/Tea)
*   **R** - **Resveratrol** & **Rutin** (Red wine/Grapes & Citrus)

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
