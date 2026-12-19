---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 229
---

# Saponification

**Definition**
Saponification is the process of alkaline hydrolysis of a fat or oil (which are chemically Triacylglycerols). This reaction is catalyzed by strong alkalis, typically potassium hydroxide (KOH) or sodium hydroxide (NaOH). 

**Products of Saponification**
The hydrolysis of a Triacylglycerol by an alkali yields two main products:
* **[[Glycerol]]**: The alcohol backbone of the fat.
* **Soaps**: The alkali salts of the [[Fatty acids]] (e.g., sodium or potassium salts). 

*Note: Sodium soaps are typically hard (resulting in bar soaps), whereas potassium soaps tend to be softer.*

> [!warning] Diagram Alert
> chemical reaction showing the alkaline hydrolysis of a triacylglycerol molecule using strong alkali to form glycerol and three soap molecules

### Saponification Number (Saponification Value)

**Definition**
The Saponification number is defined as the number of milligrams (mg) of potassium hydroxide (KOH) required to saponify exactly 1 gram of fat or oil completely.

**Biochemical Significance**
* **Indicator of Chain Length:** The Saponification number serves as a measure of the average Molecular weight and chain length of the Fatty acids present in the fat.
* **Inverse Relationship:** It is **inversely proportional** to the chain length (and molecular weight) of the Fatty acids. 
  * Fats containing *short-chain fatty acids* (like coconut oil or butter) have more molecules per gram, requiring more KOH, thus yielding a **higher saponification number**.
  * Fats containing *long-chain fatty acids* have fewer molecules per gram, requiring less KOH, thus yielding a **lower saponification number**.
* **Purity Testing:** It is a standard biochemical parameter employed in the laboratory to characterize fats and test the purity of dietary fats and oils.

### Saponification Numbers of Common Fats

| Type of Fat / Oil | Saponification Number | Characteristics of Fatty Acids |
| :--- | :--- | :--- |
| **Human Fat** | 195 – 200 | Predominantly long-chain fatty acids |
| **Butter** | 230 – 240 | Contains significant short-chain fatty acids |
| **Coconut oil** | 250 – 260 | Highly rich in short and medium-chain fatty acids |

### Comparison with Acid Hydrolysis
To understand the specific nature of Saponification, it is important to contrast it with acid hydrolysis:
* **Alkaline Hydrolysis (Saponification):** Yields Glycerol and Soaps (alkali salts of fatty acids).
* **Acid Hydrolysis:** Yields Glycerol and free Fatty acids.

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
