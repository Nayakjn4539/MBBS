---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 745
---

# Nephrogenic Adenoma

The provided sources do not contain information specifically about **Nephrogenic Adenoma** in the context of the lower urinary tract and male genital system. The sources detail other urinary tract and bladder tumors such as transitional cell papillomas, transitional cell carcinomas, squamous cell carcinomas, and adenocarcinomas, but omit nephrogenic adenoma.

However, to provide a comprehensive response to your query, I have included detailed notes on Nephrogenic Adenoma drawing from my general medical knowledge. *Please note that this information is not derived from your provided sources, and you may want to independently verify it.*

### Nephrogenic Adenoma (Nephrogenic Metaplasia)

**Definition and Pathogenesis**
Nephrogenic adenoma—often more accurately termed **nephrogenic metaplasia**—is a rare, benign lesion of the urothelial tract. It is defined by the replacement of the normal urothelium with cuboidal or columnar epithelium that histologically mimics the microscopic appearance of renal tubules. 
*   **Metaplastic Response:** In most patients, it represents a reactive, metaplastic response of the urothelium to chronic injury, irritation, or inflammation.
*   **Renal Transplant Association:** In patients who have received a renal transplant, genetic testing has revealed that the cells comprising the nephrogenic adenoma frequently originate from the shed renal tubular cells of the *donor* kidney. These donor cells implant and grow on the injured urothelium of the recipient, acting as a "transplant" of tubular cells rather than a true metaplasia of the host's own urothelium.

**Etiology and Risk Factors**
The condition is almost exclusively seen in the setting of prior urothelial injury. Common predisposing factors include:
*   Previous urologic surgery, instrumentation, or catheterization
*   Urinary calculi (stones)
*   Chronic or recurrent urinary tract infections (UTIs)
*   Intravesical therapies (such as Bacillus Calmette-Guérin [BCG] therapy)
*   Pelvic trauma or radiation

**Clinical Features**
Because it arises in the setting of irritation, symptoms are often non-specific and mimic other lower urinary tract conditions:
*   Hematuria (gross or microscopic blood in the urine)
*   Dysuria (painful urination)
*   Urinary frequency and urgency
*   Frequently, the lesion is discovered incidentally during a cystoscopy performed to monitor other urologic conditions.

**Morphology**
*   **Gross Appearance:** Lesions can be solitary or multiple. They may appear as small, papillary, polypoid, fungating, or flat velvety/erythematous mucosal lesions. While the urinary bladder is the most common site, they can arise anywhere along the urothelial tract, including the ureters and urethra.
*   **Microscopic Features:** The lesion consists of a proliferation of small hollow tubules, microcysts, and delicate papillae. These are lined by a single layer of cuboidal to flat epithelial cells. A classic histologic feature is the presence of **"hobnail" cells** (cells whose nuclei bulge prominently into the glandular lumen). The tubules are often enveloped by a thickened, eosinophilic, hyalinized basement membrane. Notably, significant nuclear atypia, prominent nucleoli, and mitotic figures are typically absent.

**Immunohistochemistry**
Immunohistochemical staining is highly useful for diagnostic confirmation and reflects the lesion's renal tubular phenotype:
*   **Positive markers:** PAX8, PAX2, AMACR (racemase), CD10, and Cytokeratin 7 (CK7).
*   **Negative markers:** Typical urothelial markers like p63 and GATA3 are lost or negative. Prostate-Specific Antigen (PSA) is also negative.

**Differential Diagnosis**
It is critical for a pathologist to distinguish nephrogenic adenoma from malignant mimics:
*   **Clear Cell Adenocarcinoma of the Urinary Tract:** Differentiated from nephrogenic adenoma by the presence of severe cytologic atypia, high mitotic activity, necrosis, and a destructive, deeply invasive growth pattern. 
*   **Prostatic Adenocarcinoma:** If the lesion is located in the prostatic urethra, it can mimic prostate cancer. Negative PSA staining and positive PAX8 staining help confirm nephrogenic adenoma.

**Treatment and Prognosis**
*   The lesion is entirely benign and lacks malignant potential.
*   Primary treatment consists of transurethral resection or fulguration of the lesion.
*   Despite being benign, nephrogenic adenoma has a high recurrence rate (up to 60%) if the underlying source of chronic urothelial irritation is not resolved.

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
