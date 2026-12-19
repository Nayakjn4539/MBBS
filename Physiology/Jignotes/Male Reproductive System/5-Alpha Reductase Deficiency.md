---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1019
---

# 5-Alpha Reductase Deficiency

**Definition**
5-alpha reductase deficiency is a rare congenital, autosomal recessive genetic disorder characterized by a mutation in the gene coding for the enzyme type 2 5-alpha reductase. This condition primarily affects genetic males (46, XY karyotype) and leads to a unique and striking form of [[male pseudohermaphroditism]]. 

**Biochemical Mechanism**
*   **Normal Pathway:** [[Testosterone]] is converted into its more potent metabolite, [[dihydrotestosterone]] (DHT), by the enzyme 5-alpha reductase. 
*   **Receptor Affinity:** DHT is the biologically active form required for the virilization of certain tissues. It possesses 2 to 3 times more binding affinity for androgen receptors than testosterone itself.
*   **Deficiency State:** The lack of this enzyme prevents the formation of DHT, removing the critical hormonal signal needed for the proper formation of the male external genitalia in utero. 

> [!warning] Diagram Alert
> Flowchart showing the normal conversion of Testosterone to Dihydrotestosterone by the enzyme 5-alpha reductase, highlighting the blockage of this pathway in the deficiency state

**Clinical Features & Presentation**

**At Birth (Neonatal Stage)**
*   **Internal Genitalia:** Develop normally as male (including testes, epididymis, vas deferens, and [[seminal vesicles]]). Their development is directly driven by testosterone and [[Mullerian inhibiting substance]] (MIS), which are unaffected by the missing enzyme.
*   **External Genitalia:** Due to the absence of DHT, the [[external genitalia]] fail to masculinize. The infant presents with ambiguous or completely female-type external genitalia (e.g., a prominent clitoris-like structure and labia-like folds). 
*   **Gonads:** Patients frequently present with undescended testes ([[cryptorchidism]]).
*   **Social Assignment:** Because the external appearance is predominantly female, these individuals are classically raised as girls.

**At Puberty ("Penis-at-12 Syndrome")**
*   **Hormonal Surge:** The onset of puberty triggers an increase in the secretion of [[luteinizing hormone]] (LH), which stimulates the [[Leydig cells]] of the testes to secrete a massive surge of testosterone into the circulation.
*   **Receptor Overload:** This dramatic elevation in testosterone is high enough to directly bind and activate the androgen receptors in the genitalia, bypassing the need for DHT amplification.
*   **Virilization:**
    *   The previously small clitoris enlarges significantly, taking on the appearance and function of a penis. This dramatic transformation earns the condition the colloquial name **"penis-at-12 syndrome"**.
    *   The patient develops characteristic male secondary sexual features: male body contours, increased muscle mass, deepening of the voice, and the onset of male libido. 
    *   The testes may finally descend into the newly formed scrotum.
*   **Psychosocial Impact:** As these physical male characteristics manifest, affected individuals typically undergo a natural shift in gender identity and successfully transition to living as men. 

**Pharmacological Correlation (Applied Aspects)**
*   **[[5-alpha reductase inhibitors]]**: The physiological principles of this congenital deficiency are utilized in modern pharmacology. Drugs such as finasteride intentionally inhibit type 2 5-alpha reductase to lower DHT levels. This is used therapeutically to treat DHT-dependent conditions such as [[benign prostatic hyperplasia]] (BPH) and [[androgenetic alopecia]] (male pattern baldness).

**Mnemonic**
> **"5-Alpha makes the Phallus"**
> Without the **5-Alpha** enzyme, the **Phallus** stays hidden and waits until puberty to finally show up!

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
