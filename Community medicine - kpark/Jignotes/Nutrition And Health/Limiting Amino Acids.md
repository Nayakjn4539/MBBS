---
id: d65a5ee1-11d1-4f86-a190-51d463928d07
status: pending
tags: []
subject: Community medicine - kpark
topic: Nutrition And Health
up: 123.1
Date: 2026-06-21
Time: 09:50
video link:
---
# Limiting Amino Acids
^kye57s
## Definition
A **limiting amino acid** is the essential amino acid (EAA) in a food protein that is relatively most deficient (or entirely absent) when compared to a standard reference protein (usually egg protein, which has a Net Protein Utilization of 100).
Because the human body requires a complete set of essential amino acids to synthesize tissue proteins, the absence or severe deficiency of even one EAA limits the utilization of all other amino acids in that food. Such proteins are biologically incomplete.

## Primary and Secondary Limiting Amino Acids
When a food source is deficient in more than one essential amino acid, we classify them based on the severity of the deficit:
- **Primary Limiting Amino Acid:** The essential amino acid that is the _most_ deficient in that specific food compared to human requirements.
- **Secondary Limiting Amino Acid:** The essential amino acid that is the _second most_ deficient.

_Example:_ In cereals, Lysine is severely deficient (Primary), and Threonine is the next most deficient (Secondary).
> **💡 Mnemonic to remember Limiting Amino Acids!**
> 
> - **C**ereals: **L**ysine & **T**hreonine $\rightarrow$ "**C**ats **L**ike **T**una"
> - **P**ulses: **M**ethionine & **C**ysteine $\rightarrow$ "**P**igs **M**unch **C**arrots"
> - **M**aize: **T**ryptophan & **L**ysine $\rightarrow$ "**M**onkeys **T**hink **L**oudly"

## Public Health & Clinical Relevance

**1. Supplementary Action of Proteins:** Man rarely derives protein from a single source. In Indian diets, the bulk of calories and proteins comes from cereals and pulses. Since cereals lack lysine and pulses lack methionine, consuming them _separately_ provides poor quality protein. However, when they are eaten _together_ (e.g., Rice and Dal, Khichdi, or Cereal-Pulse mixtures), their proteins complement each other. The excess lysine in pulses compensates for the lysine deficiency in cereals, and the excess methionine in cereals compensates for the methionine deficiency in pulses. This phenomenon is known as the **Supplementary Action of Proteins**.

_Dietary application:_ A <mark style="background:#fff88f">cereal to pulse ratio ranging from 3:1 to 5:1 provides a biologically complete amino acid profile comparable to animal protein</mark>.

**2. Prevention of Protein Energy Malnutrition (PEM):** Populations subsisting entirely on a single incomplete protein source (like only maize or only wheat) are at a much higher risk of developing Kwashiorkor (severe protein deficiency) because their bodies cannot synthesize new tissues without the missing essential amino acids.

**3. Pellagra in Maize/Sorghum Eaters:** Maize is heavily deficient in Tryptophan (a precursor to Niacin/Vitamin B3) and contains an excess of Leucine. The high leucine content actively interferes with the conversion of tryptophan to niacin. This makes maize diets highly pellagragenic, classically presenting with the 4 D's: Diarrhea, Dermatitis, Dementia, and Death.

|Food/pulse/legume/cereal name|Primary limiting amino acid|Secondary limiting amino acid|Methods to replenish/combine with different food to receive the remaining amino acid|
|---|---|---|---|
|Cereals (e.g., Rice)|Lysine|Threonine|Combine with pulses/legumes (e.g., rice and dal combination)|
|Wheat (Whole grain, Atta, Maida)|Lysine|Threonine|Eat with legumes (e.g., wheat chapatis with dal)|
|Maize (Corn, Bhutta)|Tryptophan|Lysine|Combine with pulses/legumes|
|Millets (e.g., Jowar/Sorghum, Bajra/Pearl millet, Ragi)|Lysine|Threonine|Combine with pulses/legumes|
|Pulses/Legumes (e.g., Bengal gram/Chana, Red gram/Tuvar or Arhar, Green gram/Mung, Black gram/Urd, Lentils/Masur, Peas, Beans)|Methionine|Cysteine|Combine with cereals (e.g., rice, wheat)|
|Soyabean|Methionine|None|Combine with cereals|
|Groundnut (Peanut)|Lysine|None|Combine with Bengal gram|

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
