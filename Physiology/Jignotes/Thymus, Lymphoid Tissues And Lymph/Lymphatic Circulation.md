---
status: pending
tags: []
subject: Physiology
topic: Thymus, Lymphoid Tissues And Lymph
up: 459
---

# Lymphatic Circulation

### **Overview of Lymphatic Circulation**
* The lymphatic system collects fluid and proteins that have escaped from blood capillaries and transports them back into the venous system for recirculation.
* **[[Lymph]]** is essentially a modified tissue fluid formed by transcapillary exchange and the movement of interstitial fluid into lymphatic ducts. 
* The total quantity of lymph produced is normally **2 to 3 L/day**.
* Lymph flow is significantly slower than blood flow (e.g., approximately 1 mL/min in the thoracic duct).

### **Pathway of Lymphatic Circulation**
1. **Terminal lymphatic capillaries**: [[Extracellular fluid|Interstitial fluid]] enters the lymphatic system here. These capillaries feature a specialized structure where adjacent endothelial cells overlap, forming minute, inward-facing *flap valves*. These cells are tethered to the surrounding connective tissue by anchoring filaments, ensuring the valves open when interstitial pressure rises but close to prevent backflow.
2. **Lymphatic vessels**: The fluid drains from the terminal bulbs into interconnected lymph vessels, which coalesce into increasingly larger tubular structures.
3. **Larger Lymphatic Ducts**: The walls of larger lymphatic vessels are surrounded by contractile cells (similar to vascular smooth muscle cells). Unidirectional flow is strictly maintained by the presence of larger valves.
4. **[[Lymph nodes]]**: These encapsulated lymphoid organs are interposed along the path of the lymphatic vessels to filter the lymph.
5. **Venous System**: The lymph ultimately empties into the systemic venous circulation (via the thoracic duct and right lymphatic duct).

> [!warning] Diagram Alert
> Flowchart depicting the unidirectional flow of lymph from terminal lymphatic capillaries through lymph nodes and into the systemic venous circulation

### **Organs Lacking Lymphatics**
While most tissues have lymphatic channels to drain excess fluid, lymphatics are notably **absent** in certain structures. Fluid from these areas may flow through minute interstitial spaces called *prelymphatics* instead.
* [[Central nervous system]] (CNS)
* Bone
* Cartilage
* Teeth
* [[Placenta Functions|Placenta]]
* Superficial portions of the skin
* Endomysium of skeletal muscles

> *Mnemonic to remember tissues lacking lymphatics:* 
> **B**lood **T**ransfusions **C**an **P**revent **C**NS **S**tress 
> (**B**one, **T**eeth, **C**artilage, **P**lacenta, **C**NS, **S**kin/superficial)

### **Factors Facilitating Lymph Flow**
Lymph flow is propelled forward by several extrinsic and intrinsic mechanisms:
1. **Skeletal muscle contraction**: Intermittent external compression squeezes the lymphatic vessels, pushing lymph forward.
2. **Negative intrathoracic pressure**: Created during inspiration, this pressure gradient draws lymph upward toward the thoracic cavity.
3. **Venous suction effect**: Created by the higher velocity of blood flow in the large veins into which the major lymphatic ducts drain.
4. **Intrinsic contractions**: The contractile cells surrounding larger lymphatic vessels actively pump lymph.
5. **Lymphagogues**: Substances that increase lymph flow. Typically, any physiological agent that increases capillary permeability acts as a lymphagogue by increasing the volume of interstitial fluid.

### **Composition of Lymph**
Lymph composition varies depending on the specific tissue it drains. Generally, its colloidal osmotic pressure is lower than that of plasma. When lymph contains high concentrations of lipids (especially from the gastrointestinal tract), it takes on a milky white appearance and is known as **chyle**.

| Constituent | Characteristics |
| :--- | :--- |
| **Proteins** | 2-6 mg% (highest concentration is found in lymph draining from the liver) |
| **Lipids** | Highly abundant in intestinal lacteals (major route for absorbed dietary fats) |
| **Carbohydrates** | Concentration is generally lower than in blood plasma |
| **[[Clotting factors]]** | Primarily found in lymph draining from the liver |
| **Cells** | Predominantly [[lymphocytes]] and a few [[monocytes]] |
| **Ions** | Contains [[sodium]], [[potassium]], [[calcium]], chloride, sulfates, and phosphate |
| **Water** | Acts as the major solvent |

### **Functions of Lymphatic Circulation**
* **Fluid and Protein Recovery**: Returns approximately one-tenth of the filtered capillary fluid back to the bloodstream. It is the only route by which high-molecular-weight proteins can be reabsorbed from the tissue spaces. The amount of protein returned daily equals 25-50% of the total circulating plasma protein.
* **Nutrient Transport**: Acts as the primary transport route for long-chain fatty acids, [[cholesterol]], and fat-soluble vitamins absorbed from the intestine.
* **Immune Defense**: Carries foreign antigens, pathogens, and cellular debris to the lymph nodes, where lymphocytes and tissue [[macrophages]] mount immune responses and perform phagocytosis.
* **Prevention of [[Edema]]**: Inadequate lymphatic drainage (e.g., due to parasitic infection or surgical removal of lymph nodes like in a radical mastectomy) leads to the accumulation of interstitial fluid and proteins, causing [[lymphedema]].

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
