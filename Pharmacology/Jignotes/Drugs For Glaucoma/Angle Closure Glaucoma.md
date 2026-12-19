---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Glaucoma
up: 115
---

# Angle Closure Glaucoma

### **Pathophysiology of Angle Closure Glaucoma**
Angle closure glaucoma (also known as closed-angle glaucoma) occurs in anatomically susceptible eyes when the drainage of [[aqueous humor]] is physically obstructed. 

*   **Mechanism of Pupillary Block**: The condition typically begins with partial dilation of the pupil, which alters the force vectors between the [[iris]] and the [[lens]].
*   **Aqueous Trapping**: This structural shift prevents the aqueous humor from passing from the posterior chamber through the pupil into the anterior chamber.
*   **Angle Closure**: The trapped fluid increases pressure in the posterior chamber, causing anterior bowing of the iris. The iris root is pushed against the angle wall, effectively covering the trabecular meshwork.
*   **Result**: This closes the filtration angle and causes a rapid, marked elevation in intraocular pressure (IOP), leading to an acute attack of pupillary-block angle-closure glaucoma. 

> [!warning] Diagram Alert
> Cross-section of the eye showing the anterior and posterior chambers, illustrating the pupillary block mechanism where the iris bows forward to occlude the trabecular meshwork

### **Precipitating Factors**
In susceptible patients, an acute attack can be triggered by drugs that cause mydriasis (pupil dilation). These drugs are strictly contraindicated in individuals with narrow angles:
*   **Anticholinergic drugs** (e.g., [[atropine]], cyclopentolate, homatropine, tropicamide)
*   **Sympathomimetic drugs** (e.g., ephedrine, [[Vasopressor Agents#Phenylephrine|phenylephrine]])
*   **Antihistamines**

### **Medical Management (Drug Therapy)**
The primary goal of short-term medical management is to rapidly reduce the acute elevation of intraocular pressure and decrease [[corneal edema]] to safely prepare the patient for definitive surgical treatment. 

*Mnemonic to remember the sequence of acute medical management:* **MAP**
*   **M**annitol (reduces fluid volume)
*   **A**cetazolamide (reduces fluid production)
*   **P**ilocarpine (opens the drainage angle)

#### **Table: Pharmacotherapy for Acute Angle Closure Glaucoma**
| Drug Class | Specific Agent | Mechanism of Action & Clinical Role |
| :--- | :--- | :--- |
| **[[Osmotic diuretics]]** | **[[Mannitol]]** | Administered via IV infusion (e.g., 20% solution over 1 hour). It transiently raises plasma osmolarity, creating an osmotic gradient that draws water out of the aqueous humor and vitreous humor, rapidly lowering intraocular pressure. |
| **[[Carbonic anhydrase inhibitors]]** | **[[Acetazolamide]]** | Given orally or intravenously. It inhibits the carbonic anhydrase enzyme in the [[ciliary body]], directly decreasing the active secretion and production of aqueous humor. |
| **Cholinergic agonists** / **Miotic agents** | **[[Cholinergic Drugs\|Pilocarpine]]** | Applied topically as eye drops. It induces miosis (pupillary constriction) by contracting the sphincter pupillae muscle. This mechanically pulls the iris away from the trabecular meshwork, reopening the filtration angle. *Note: It is most effective after the intraocular pressure has been initially normalized with Mannitol.* |

### **Definitive Treatment (Surgical)**
While drugs are crucial for breaking the acute attack, the definitive, long-term management of angle closure glaucoma is structural. 
*   **Objective**: To equalize pressure across the pupil, flatten the iris, and re-establish physiological outflow. 
*   **Procedures**: This is achieved by creating an alternative pathway for the aqueous humor to bypass the pupil. The procedures of choice are **laser iridotomy** or **surgical iridectomy**, where a small hole is made in the peripheral iris.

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
