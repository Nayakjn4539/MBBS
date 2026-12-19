---
status: pending
tags: []
subject: Microbiology
topic: Introduction And History Of Microbiology
up: 2
---

# Louis Pasteur

### **Contributions of Louis Pasteur to Microbiology**

*   He is widely recognized and celebrated as the **father of [[Infective endocarditis#Microbiology|microbiology]]**.
*   **Germ Theory of Disease**: He definitively disproved the theory of spontaneous generation (abiogenesis) and established that all forms of life arise from their like. He postulated the germ theory, stating that diseases are not caused by bad air or vapors, but by microorganisms present in the environment.
*   **Principles of Fermentation**: He established that fermentation is caused by microbial agents and proposed using these principles for the preservation of food. He also noted that different types of fermentation are associated with distinct types of microorganisms.
*   **[[Food Hygiene and Milk Pasteurization|Pasteurization]]**: He described the method of pasteurization, a revolutionary process used for the preservation of milk and other beverages.
*   **[[Sterilization Techniques]]**: He introduced fundamental sterilization techniques and developed essential laboratory equipment, including the [[steam sterilizer]], [[Dry heat Sterilizer#Hot Air Oven|hot air oven]], and autoclave.
*   **Liquid Media Concept**: He pioneered the use of liquid culture media, specifically utilizing nutrient broth to cultivate and grow microorganisms in the laboratory.
*   **Development of [[Live Attenuated Vaccines]]**: He introduced the concept of utilizing attenuated live vaccines for prophylactic use. He successfully developed vaccines against three major diseases:
    *   **[[Anthrax]]**.
    *   **Fowl cholera**: Discovered after an accidental observation that old cholera bacillus cultures lost their pathogenicity but retained their ability to protect birds against subsequent infections.
    *   **[[Rabies]]**: Developed a milestone vaccine using the dried spinal cord of rabbits infected with the fixed virus.

> [!warning] Diagram Alert
> Illustration of the swan-neck flask experiment demonstrating the disproval of spontaneous generation

### **Mnemonic for Pasteur's Vaccines**

To easily remember the three major vaccines developed by Pasteur, use the mnemonic **FAR**:
*   **F** – **Fowl cholera**
*   **A** – **Anthrax**
*   **R** – **Rabies**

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
