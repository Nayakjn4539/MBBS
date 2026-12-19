---
status: pending
tags: []
subject: Pharmacology
topic: Anticholinergic Drugs
up: 82
---

# Mydriatics

### Mydriatics and Cycloplegics 

In the context of anticholinergic drugs, mydriatics are agents used primarily in ophthalmology to dilate the pupil and paralyze accommodation. They are topically applied to the eye as drops or ointments.

#### Mechanism of Action
Anticholinergic ophthalmic drugs exert their effects by competitively blocking [[muscarinic receptors]] (specifically the M3 subtype) in the intraocular structures. 
1. **Action on the Iris:** Blockade of muscarinic receptors on the circular muscle of iris (sphincter pupillae) prevents its constriction. This allows the sympathetically innervated dilator pupillae to act unopposed, resulting in passive mydriasis (pupillary dilation).
2. **Action on the Ciliary Body:** Blockade of receptors on the [[Uveal Tract#Ciliary Muscle|ciliary muscle]] causes its relaxation. This flattens the lens, fixing the eye for far vision, and results in a temporary loss of accommodation known as cycloplegia.

> [!warning] Diagram Alert
> mechanism of action of anticholinergic mydriatics on the circular muscle of the iris and ciliary muscle

#### Classification and Pharmacokinetics
The choice of an anticholinergic mydriatic depends heavily on its duration of action, which dictates its clinical indication. 

| Drug | Relative Duration | Key Clinical Uses and Features |
| :--- | :--- | :--- |
| **[[Atropine]]** | Longest acting (most potent) | Used as a 1% ointment. Preferred for refraction testing in children. Therapeutically used to prevent synechiae formation in [[Anterior Uveitis\|uveitis]] and [[corneal ulcer]]. |
| **Homatropine** | Intermediate | General ophthalmic procedures requiring prolonged dilation. |
| **Cyclopentolate** | Intermediate | Frequently used for refraction testing and minor ophthalmic procedures. |
| **Tropicamide** | Shortest acting | Drug of choice for routine ocular fundus examination and refraction testing in adults due to rapid recovery time. |

> *💡 **Funny Mnemonic for Anticholinergic Mydriatics:** * 
> **A**ll **H**uge **C**ats **T**hink 
> * **A**tropine (Longest action - **A**lways there)
> * **H**omatropine
> * **C**yclopentolate
> * **T**ropicamide (Shortest action - **T**ransient **T**rip)

#### Major Clinical Indications
* **Diagnostic Uses:**
  * **Refraction testing:** Used to paralyze accommodation (via cycloplegia) so that the true refractive error of the eye can be accurately measured. Atropine is used in small children because their ciliary muscles have very strong tone, whereas Tropicamide is preferred in adults.
  * **Ocular fundus examination:** Used to dilate the pupil (via passive mydriasis) to allow a clear view of the [[retina]], [[optic disc]], and posterior segment of the eye.
* **Therapeutic Uses:**
  * **Iridocyclitis and Uveitis:** Atropine acts to relieve pain by relaxing the inflamed [[iris]] and ciliary muscle. Crucially, it prevents synechiae formation (adhesion of the iris to the lens).
  * **Corneal ulcer:** Provides rest to the affected eye and mitigates secondary inflammatory responses.

#### Adverse Effects
* **Ocular:** 
  * **Photophobia:** Due to the widely dilated pupil failing to constrict in response to bright light.
  * **Blurring of near vision:** Caused by the paralysis of accommodation.
* **Systemic (especially in children or via nasolacrimal drainage):** Dry mouth, tachycardia, flushed skin, or fever. 

#### Important Contraindication
* **Closed angle glaucoma:** Anticholinergic mydriatics are absolutely contraindicated in patients with shallow anterior chambers. Dilation of the pupil crowds the iridocorneal angle, blocking the drainage of [[aqueous humor]] and potentially precipitating a severe, vision-threatening attack of [[acute congestive glaucoma]].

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
