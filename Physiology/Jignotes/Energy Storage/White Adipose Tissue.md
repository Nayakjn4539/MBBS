---
status: pending
tags: []
subject: Physiology
topic: Energy Storage
up: 765
---

# White Adipose Tissue

### **White Adipose Tissue (WAT) and Energy Storage**

White adipose tissue is a highly dynamic and specialized connective tissue whose primary function is the storage of energy in the form of lipids, while also serving as a major endocrine organ. 

#### **Morphological Characteristics and Distribution**
*   **Cellular Structure:** White adipose tissue is composed of ordinary lipocytes (adipocytes). Each cell contains a single large droplet of white fat (a unilocular structure), which pushes the nucleus and cytoplasm to the periphery of the cell. 
*   **Anatomical Location:** It is distributed widely throughout the body but is concentrated primarily in subcutaneous and intraabdominal fat depots.
*   **Innervation:** The principal sympathetic innervation of white fat depots is directed solely at the [[blood vessels]] supplying the tissue, unlike other fat types where the adipocytes themselves are directly innervated. 

#### **Role in Energy Storage and Mobilization**
White adipose tissue operates as the body's primary energy reservoir, undergoing continuous breakdown and resynthesis of [[triglycerides]] based on the body's metabolic phase. 

*   **The Digestive Phase (Energy Storage):**
    *   Following a meal, the body enters an anabolic state heavily influenced by [[insulin]].
    *   [[Chylomicrons]] and very low-density lipoproteins (VLDL) deliver [[free fatty acids]] (transported as triglycerides) directly to adipocytes for storage. 
    *   Simultaneously, intracellular [[glucose]] is metabolized into [[fatty acids]], and neutral fats are synthesized and stored within the large lipid droplet. 
*   **The Fasting Phase (Energy Mobilization):**
    *   During fasting or periods of high energy demand (e.g., exercise), neutral fat stored in the lipocytes is broken down. 
    *   This process, known as [[lipolysis]], releases free fatty acids (FFAs) into the systemic circulation. 
    *   These free fatty acids travel bound to [[albumin]] and are delivered to tissues like skeletal and cardiac muscle to be oxidized for energy. 

> [!warning] Diagram Alert
> Flowchart demonstrating lipid metabolism in white adipose tissue, including lipogenesis during the fed state and lipolysis during the fasting state

#### **Endocrine Functions**
Beyond energy storage, white adipose tissue plays a critical role in [[Adipocyte Differentiation|energy homeostasis]] through its endocrine functions. It secretes a variety of hormones and cytokines collectively referred to as adipocytokines or adipokines. 
*   **[[Leptin]]:** This hormone acts directly on the Adrenal Gland to promote satiety, effectively signaling the brain that energy stores are sufficient. 
*   **Adiponectin:** Another key hormone produced by adipose tissue that is involved in regulating glucose levels and fatty acid breakdown. 

> **Mnemonic for Adipocyte Hormones:** 
> **L**eptin leaves you **L**ess hungry (promotes satiety). 
> **A**diponectin **A**dds insulin sensitivity.

#### **Comparison: White Adipose Tissue vs. Brown Adipose Tissue**
To fully understand white adipose tissue, it is helpful to contrast it with [[Nonshivering Thermogenesis|brown adipose tissue]], which serves a completely different metabolic purpose. 

| Feature | White Adipose Tissue | Brown Adipose Tissue |
| :--- | :--- | :--- |
| **Fat Droplet Structure** | Single large droplet (unilocular) | Several small droplets (multilocular) |
| **Mitochondrial Density** | Low | Extremely high (gives the tissue its brown color) |
| **Primary Function** | Energy storage and endocrine signaling | [[Thermogenesis]] (heat production) |
| **Sympathetic Innervation** | Restricted to the blood vessels | Extensive innervation on both blood vessels and [[Adipocyte Differentiation\|fat cells]] |
| **Specialized Proteins** | Lacks uncoupling proteins | Contains uncoupling protein 1 (UCP1) which short-circuits ATP production to generate heat |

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
