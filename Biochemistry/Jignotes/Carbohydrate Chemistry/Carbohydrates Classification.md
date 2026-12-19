---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 152
---

# Carbohydrates Classification

# Carbohydrate Classification and Chemistry

[[Carbohydrates]] (also known as saccharides) are defined chemically as aldehyde or ketone derivatives of higher polyhydric alcohols, or compounds which yield these derivatives on hydrolysis. They are the most abundant organic molecules in nature and primarily contain carbon, hydrogen, and oxygen. The general empirical formula for many simple carbohydrates is (CH2O)n or CnH2nOn. 

> [!warning] Diagram Alert
> Flowchart demonstrating the classification of carbohydrates branching into monosaccharides, disaccharides, oligosaccharides, and polysaccharides

Based on the number of sugar units they possess, carbohydrates are broadly classified into four major groups: [[monosaccharides]], [[disaccharides]], oligosaccharides, and polysaccharides. 

### 1. Monosaccharides (Simple Sugars)
Monosaccharides consist of a single sugar unit and cannot be hydrolyzed further into simpler forms. They are the building blocks of all complex carbohydrates. 

They are subclassified based on two criteria:
*   **Based on the functional group:**
    *   **Aldoses:** Sugars containing an aldehyde group (–CHO). 
    *   **Ketoses:** Sugars containing a keto group (–CO). 
*   **Based on the number of carbon atoms:** Ranging from 3 to 7 carbons (trioses, tetroses, [[pentoses]], hexoses, and heptoses).

| Carbon Atoms | Category Name | Examples of Aldoses | Examples of Ketoses |
| :--- | :--- | :--- | :--- |
| 3 | Trioses | Glyceraldehyde | Dihydroxyacetone |
| 4 | Tetroses | Erythrose | Erythrulose |
| 5 | Pentoses | Ribose, Xylose | Ribulose, Xylulose |
| 6 | Hexoses | [[Glucose]], [[Galactose]], [[Mannose]] | [[Fructose]] |
| 7 | Heptoses | Glucoheptose | Sedoheptulose |

### 2. Disaccharides
Disaccharides consist of two monosaccharide units joined together by an *O-glycosidic bond*. On hydrolysis, they yield two molecules of the same or different monosaccharides. Their general formula is Cn(H2O)n-1. 

Disaccharides are subclassified based on the presence or absence of a free reducing (aldehyde or ketone) group:

| Type of Disaccharide | Defining Feature | Examples & Composition |
| :--- | :--- | :--- |
| **Reducing Disaccharides** | Have a free aldehyde or keto group | **[[Maltose]]** (Glucose + Glucose, α-1→4 linkage)<br>**[[Lactose]]** (Galactose + Glucose, β-1→4 linkage)<br>**[[Carbohydrates Classification\|Isomaltose]]** (Glucose + Glucose, α-1→6 linkage) |
| **Non-reducing Disaccharides** | No free aldehyde or keto group (functional groups are involved in the glycosidic bond) | **[[Sucrose]]** (Glucose + Fructose, α-1→2β linkage)<br>**[[Disaccharides#Trehalose\|Trehalose]]** (Glucose + Glucose, α-1→1α linkage) |

> **Mnemonic for Non-reducing Disaccharides:** 
> **"STop!"** 
> **S**ucrose and **T**rehalose have **STopped** reducing (because they are non-reducing sugars).

### 3. Oligosaccharides
Oligosaccharides are condensation products that yield 3 to 10 monosaccharide units on hydrolysis. 
*   They are often found attached to proteins as [[glycoproteins]] or to lipids as [[glycolipids]]. 
*   A key example is maltotriose.
*   Blood group substances also belong to this category as oligosaccharide chains.

### 4. Polysaccharides (Glycans)
Polysaccharides yield more than ten molecules of monosaccharides on hydrolysis. They have high molecular weights, are usually tasteless, and form colloids with water. They are subclassified into two main groups:

#### A. Homopolysaccharides (Homoglycans)
These are polymers of the same repeating monosaccharide units. 
*   **[[Starch]]:** The carbohydrate reserve of plants and the most important dietary source for higher animals. It is composed of unbranched amylose (α-1→4 linkages) and branched amylopectin (α-1→4 and α-1→6 linkages).
*   **[[Glycogen]] (Animal Starch):** The major storage form of carbohydrate in animals, found mostly in liver and muscle. Its structure is similar to amylopectin but is much more highly branched.
*   **[[Cellulose]]:** A structural constituent of plant cell walls. It is a linear polymer of β-D-glucose joined by β-1→4 linkages. Humans cannot digest cellulose due to a lack of the enzyme cellulase, but it forms crucial dietary fiber.
*   **Inulin:** A polymer of fructose (a fructosan) linked by β-2→1 bonds. It is used clinically to assess kidney function by measuring the glomerular filtration rate (GFR).
*   **Dextrans:** Highly branched bacterial and yeast [[homopolysaccharides]] made of α-D-glucose. They are used therapeutically as a plasma volume expander. 

#### B. Heteropolysaccharides (Heteroglycans)
These are polymers of different monosaccharide units or their derivatives. The most biologically important heteroglycans are [[Mucopolysaccharides]], also known as [[Glycosaminoglycans]] (GAGs). 
*   **Glycosaminoglycans:** Composed of repeating disaccharide units containing an amino sugar and a uronic acid. They carry large numbers of negative charges and form the ground substance of the [[Pathogenesis of Atherosclerosis|extracellular matrix]].
*   **Examples of GAGs:**
    *   *Sulfate-free:* **[[Hyaluronic acid]]** (serves as a lubricant and shock absorbent in synovial fluid).
    *   *Sulfate-containing:* **[[Chondroitin sulfate]]** (cartilage and bone), **[[Dermatan sulfate]]** (skin and blood vessels), **[[Heparin]]** (intracellular anticoagulant in mast cells), and **[[Keratan sulfate]]** (maintains corneal transparency).

### Biomedical Importance of Carbohydrates
*   They are the chief dietary source of energy for living organisms (e.g., glucose).
*   They act as an immediate energy storage form (e.g., glycogen in animal tissue).
*   They participate in the structure of cell membranes and mediate cellular functions such as cell growth, adhesion, and fertilization (as glycoproteins and glycolipids).
*   Degradation products of carbohydrates act as precursors for the synthesis of other essential biomolecules like [[fatty acids]], [[cholesterol]], and [[amino acids]].
*   Inherited deficiencies of specific enzymes in carbohydrate metabolism can lead to severe diseases, such as [[galactosemia]], [[glycogen storage diseases]], and [[lactose intolerance]].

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
