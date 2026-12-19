---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 117
---

### Kinetics of Two-Substrate Chemical Reactions

In biological systems, the majority of enzymatic reactions involve the interaction of two or more substrates yielding two or more products. These are widely referred to as **Bi-Bi reactions**. To understand the [[Michaelis-Menten theory|enzyme kinetics]] of these reactions, they are primarily classified based on the sequence of substrate binding and product release. 

Broadly, two-substrate reactions proceed via two major kinetic mechanisms:
1. **Sequential mechanism** (Single displacement)
2. **Ping-pong mechanism** (Double displacement)

---

#### 1. Sequential Mechanism (Single Displacement)
In a sequential mechanism, *both* substrates must bind to the [[Enzyme|enzyme]] before any product is released. This results in the formation of a transient **ternary complex** consisting of the enzyme and both substrates (E-A-B). 

Depending on whether the substrates must bind in a strict order, this mechanism is further subdivided:

##### A. Ordered Sequential Mechanism
* **Mechanism:** The substrates must bind to the [[active site]] in a strictly defined, compulsory sequence. Substrate A (often a coenzyme) must bind first, causing a conformational change that allows Substrate B to bind.
* **Release:** The products are also released in a specific, ordered sequence.
* **Classic Examples:** [[Oxidoreductases]] (e.g., [[Lactate dehydrogenase]], Alcohol dehydrogenase) requiring NAD+ or [[NADH]]. The coenzyme binds first, followed by the specific metabolic substrate.

##### B. Random Sequential Mechanism
* **Mechanism:** There is no compulsory order for substrate binding. The enzyme can bind Substrate A first or Substrate B first. 
* **Release:** Product release is similarly random. 
* **Classic Examples:** Many Kinases (e.g., [[Hexokinase]], [[Creatine kinase]]) where either [[Adenosine Triphosphate|ATP]] or the target substrate can bind to the enzyme first.

> [!warning] Diagram Alert
> Cleland representation showing ordered and random sequential mechanisms with the formation of a central ternary E-A-B complex

---

#### 2. Ping-Pong Mechanism (Double Displacement)
In a ping-pong mechanism, the first substrate binds and a product is released *before* the second substrate can even bind. Crucially, **no ternary complex is ever formed**. 

* **Mechanism:** 
  1. Substrate A binds to the enzyme.
  2. A reaction occurs, transferring a functional group from Substrate A to the enzyme, forming a covalently **modified enzyme intermediate** (E*). 
  3. The first product (Product P) is released. (This is the "Ping").
  4. Substrate B then binds to the modified enzyme intermediate (E*).
  5. The functional group is transferred to Substrate B, releasing the second product (Product Q) and regenerating the original enzyme (E). (This is the "Pong").
* **Classic Examples:** 
  * **Aminotransferases** (or **Transaminases**): Use Pyridoxal phosphate (PLP) as a coenzyme to transfer an amino group from an amino acid to a keto acid.
  * **[[Serine proteases]]**: E.g., Chymotrypsin, [[Trypsin]].

> [!warning] Diagram Alert
> Cleland representation showing the ping-pong mechanism where the enzyme cycles between a native state (E) and a modified state (E*) without forming a ternary complex

---

#### Distinguishing Mechanisms Using Lineweaver-Burk Plots

To differentiate between a sequential mechanism and a ping-pong mechanism in a laboratory setting, kinetic assays are performed. The concentration of Substrate A is varied while the concentration of Substrate B is kept constant at different fixed levels. The results are plotted on a **double reciprocal plot** (or **Lineweaver-Burk plot**).

* **Sequential Mechanisms:** Produce a graph with a set of **intersecting lines**. The lines intersect to the left of the y-axis, indicating that the binding of the first substrate affects the binding affinity of the second substrate (formation of a ternary complex).
* **Ping-Pong Mechanisms:** Produce a graph with a set of **parallel lines**. Changing the concentration of the second substrate alters both the apparent $V_{max}$ and apparent $K_m$ proportionately, generating parallel kinetic plots.

> [!warning] Diagram Alert
> Side-by-side comparison of Lineweaver-Burk plots: Intersecting lines for sequential mechanisms vs. Parallel lines for ping-pong mechanisms

---

#### Summary Comparison Table

| Feature | Sequential Mechanism | Ping-Pong Mechanism |
| :--- | :--- | :--- |
| **Binding sequence** | Both substrates bind before product release | First substrate binds, first product released before second substrate binds |
| **Ternary complex** | **Formed** (Enzyme-Substrate A-Substrate B) | **Never formed** |
| **Enzyme state** | Remains unmodified during binding | Forms a transient **modified enzyme intermediate** |
| **Lineweaver-Burk plot** | Intersecting lines | Parallel lines |
| **Subtypes** | Ordered and Random | None |
| **Classic Examples** | Dehydrogenases, Kinases | Aminotransferases, Serine proteases |

---

#### Fun Mnemonic! 

To easily remember the characteristics of the Ping-Pong mechanism, just remember the game **PING PONG** is played with **PIN**s:
* **P** - **Parallel** lines on the Lineweaver-Burk plot
* **I** - **Intermediate** (covalently modified enzyme) is formed
* **N** - **No** ternary complex ever forms!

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
