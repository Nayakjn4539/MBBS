---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 108
---

# Discuss the advantages and limitations of using a

### **<u>High Sensitivity in Screening Tests</u>**

**Sensitivity** is the ability of a screening test to accurately identify all individuals who actually have the disease (i.e., true positives). A test with *high sensitivity* ensures that the vast majority of diseased individuals will test positive, resulting in very few false negatives.

#### **<u>Advantages of a High Sensitivity Test</u>**
*   **Minimal False Negatives:** A highly sensitive test rarely misses true cases of the disease, preventing sick patients from receiving dangerous "false reassurance" and delaying treatment.
*   **Ideal for Lethal Diseases:** High sensitivity is strictly desired for fatal conditions (like cervical cancer or breast cancer) where early detection markedly improves the ultimate prognosis. In these scenarios, a proportion of false-positives is highly tolerable as long as no true cases are missed. 
*   **Excellent for "Ruling Out" (Exclusion):** Because false negatives are exceedingly rare, a negative result in a highly sensitive test reliably excludes the presence of the disease.

#### **<u>Limitations of a High Sensitivity Test</u>**
*   **Inverse Relationship with Specificity:** Increasing a test's sensitivity usually requires shifting the diagnostic cut-off point, which invariably decreases its specificity.
*   **High False Positives:** Due to the compromised specificity, many normal, healthy people will be incorrectly classified as "diseased".
*   **Patient Distress and Expense:** False-positive results subject perfectly healthy individuals to further invasive diagnostic testing, leading to physical discomfort, extreme mental anxiety, and unnecessary financial expenses.
*   **Overburdens Healthcare Infrastructure:** The healthcare system can easily become overwhelmed and overburdened with the diagnostic demands required to evaluate all the false-positive cases.
*   **Loss of Credibility:** A continuous high rate of false positives can ultimately bring discredit to the entire mass screening program.

#### **<u>Classical Example</u>**
**Screening for Breast Cancer:**
Breast cancer is a highly lethal disease where missing a single case (a false negative) can be fatal. Therefore, screening modalities are designed to have extremely *high sensitivity* to ensure almost all cancers are caught. 

*The Trade-off:* Imagine a new breast cancer screening test is introduced with a staggering **98% sensitivity** but 95% specificity. If this test is applied to a population of 10,000 asymptomatic women where the actual prevalence of breast cancer is low (1%), the test will successfully detect 98 out of 100 true cancer cases. However, because of the 5% false-positive rate (100% - 95% specificity), it will also falsely flag **495 healthy women** as having cancer. 

While the test saved 98 lives, those 495 healthy women will now suffer extreme anxiety and undergo expensive, invasive follow-up breast biopsies to conclusively rule out cancer. Despite this limitation, the high sensitivity is tolerated because the benefit of saving lives outweighs the diagnostic burden. 

#### **<u>Mnemonic</u>**
> **SnNOut**
> **S**e**n**sitive test when **N**egative rules **Out** the disease.
> *(Funny trick to remember: Think of a highly sensitive bloodhound dog "Sniffing Noses Out". The dog is so sensitive it sniffs out every single suspect. Therefore, if the dog DOES NOT bark (negative result), you can be 100% sure the suspect is ruled OUT!)*

#### **<u>Clinical Relevance</u>**
When an epidemiologist or clinician selects a screening test, the choice heavily depends on the disease characteristics. If a disease is highly lethal but treatable when caught early (e.g., cancers, HIV), the priority must always be **High Sensitivity** to ensure early case detection. Conversely, for diseases where early treatment doesn't markedly alter the outcome, or where a false-positive diagnosis carries a heavy social stigma, prioritizing high specificity is a better approach to limit the strain on diagnostic resources.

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
