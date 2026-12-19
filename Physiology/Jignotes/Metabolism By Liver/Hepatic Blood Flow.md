---
status: pending
tags: []
subject: Physiology
topic: Metabolism By Liver
up: 739
---

# Hepatic Blood Flow

### Overview of Hepatic Blood Flow
The liver receives a massive and uniquely organized dual blood supply, accounting for approximately **25% to 28% of the resting [[cardiac output]]** (roughly 1350 to 1500 mL/min). This high perfusion rate is essential for the liver to perform its metabolic, detoxifying, and excretory functions. 

> [!warning] Diagram Alert
> Schematic flowchart showing the dual blood supply (portal vein and hepatic artery) merging into the hepatic sinusoids, draining into the central vein, and exiting via the hepatic veins to the inferior vena cava

### Dual Blood Supply
The liver receives its blood from two distinct sources: the portal vein and the hepatic artery. Blood from both sources mixes within the hepatic sinusoids before draining into the central vein.

| Feature | Portal Vein | Hepatic Artery |
| :--- | :--- | :--- |
| **Volume Contribution** | ~75% of total hepatic blood flow (approx. 1050 mL/min) | ~25% of total hepatic blood flow (approx. 300 mL/min) |
| **Oxygen Content** | Partially deoxygenated (provides ~25% of the liver's $O_2$ requirement) | Fully oxygenated (provides ~75% of the liver's $O_2$ requirement) |
| **Source** | Venous drainage from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]], [[spleen]], and [[pancreas]] | Branch of the celiac trunk from the aorta |
| **Primary Payload** | Absorbed nutrients, ingested toxins, and [[bilirubin]] | Oxygen for hepatic metabolic demands |

*Mnemonic:* To remember the roles of the dual supply: **"P-A"** 
*   **P**ortal vein brings **P**lenty of nutrients.
*   **A**rtery brings **A**ir (oxygen).

### Pressure Dynamics and Vascular Resistance
The hepatic vascular system is a high-volume, extremely low-resistance circuit. 
*   **Hepatic Artery Pressure:** ~90 mm Hg (systemic arterial pressure).
*   **Portal Vein Pressure:** ~9 to 10 mm Hg.
*   **Hepatic Sinusoids Pressure:** ~2 to 3 mm Hg.
*   **Hepatic Vein / Inferior Vena Cava Pressure:** ~0 mm Hg.

Because the pressure gradient from the portal vein to the hepatic vein is exceedingly small (only about 9 mm Hg difference), any minimal increase in central venous pressure (e.g., right-sided [[heart failure]]) is readily transmitted backward, causing profound hepatic congestion.

### Microcirculation: The Hepatic Acinus
Blood flows through the hepatic triad (branches of the portal vein and hepatic artery) into the hepatic sinusoids, percolating between plates of [[Bilirubin Metabolism|hepatocytes]].

*   **Endothelial Cells:** The endothelial lining of the sinusoids contains large gaps or fenestrations and completely lacks a continuous basement membrane.
*   **Space of Disse (Perisinusoidal Space):** A narrow gap between the endothelium and hepatocytes. The high permeability of the sinusoids allows large molecules like [[albumin]] and other [[plasma proteins]] to pass freely into the Space of Disse to be metabolized or excreted.
*   **[[Kupffer Cells]]:** Resident [[macrophages]] anchored to the sinusoidal endothelium. They effectively phagocytize enteric bacteria, debris, and senescent red blood cells from the portal blood.

#### Zonal Distribution of Blood Flow
The hepatic acinus is divided into functional zones based on blood flow and oxygen delivery:
1.  **Zone 1 (Periportal):** Closest to the blood supply. Highest oxygen and nutrient delivery. Most active in detoxification and most resilient to hypoxic injury (but most susceptible to oxidative injury).
2.  **Zone 2 (Midzonal):** Intermediate characteristics.
3.  **Zone 3 (Pericentral):** Closest to the central vein. Receives the least oxygen, making these hepatocytes highly susceptible to [[Acute Limb ischemia|ischemia]] and anoxic injury (e.g., during [[hypovolemic shock]]).

### Regulation of Hepatic Blood Flow
*   **Hepatic Arterial Buffer Response:** There is an interactive, reciprocal relationship between portal venous flow and hepatic arterial flow. When portal blood flow decreases, hepatic arterial flow compensatory increases to maintain adequate oxygen delivery and total perfusion. However, this compensation is partial; it cannot fully offset massive drops in portal flow.
*   **Sympathetic Innervation:** The liver is innervated by sympathetic vasoconstrictor fibers. During generalized sympathetic discharge (e.g., severe hypotension, hemorrhage), extreme vasoconstriction of both hepatic arterioles and portal venules can heavily divert blood away from the liver and into the systemic circulation. 
*   **Blood Reservoir Function:** The highly compliant hepatic venous system acts as a major blood reservoir. The liver normally holds ~15% of the total [[Blood Volume Measurement|blood volume]]. During systemic blood loss, sympathetic stimulation can mobilize several hundred milliliters of blood from the liver into the general circulation to support blood pressure.

### Clinical & Applied Physiology

*   **[[Chronic Liver Disease|Cirrhosis]]:** Chronic liver injury (e.g., alcoholism, nonalcoholic steatohepatitis) destroys parenchymal cells, replacing them with fibrotic scar tissue. This fibrosis compresses the hepatic sinusoids, drastically increasing vascular resistance.
*   **[[Portal Hypertension]]:** As resistance increases from cirrhosis, portal pressure rises. To bypass the blockage, blood finds alternative collateral routes (e.g., [[esophageal varices]]), which are thin-walled and highly prone to life-threatening rupture.
*   **[[Ascites]]:** Elevated sinusoidal pressure forces protein-rich fluid to weep rapidly from the surface of the liver into the peritoneal cavity, overwhelming lymphatic drainage and causing massive abdominal swelling.
*   **Intestinal Necrosis in Shock:** Due to the countercurrent exchange in intestinal villi, systemic shock significantly reduces oxygen reaching the tips of the villi. If hepatic and splanchnic blood flow plummets drastically, extensive necrosis of the intestinal villi occurs, promoting fatal sepsis.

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
