---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 577
---

# catheterization of bladder

### **Catheterization of Bladder in Children**

Bladder catheterization is a fundamental and often life-saving bedside procedure to access the [[urinary bladder]] for therapeutic and diagnostic purposes. It involves strict aseptic technique to prevent iatrogenic [[nosocomial infections]].

#### **Indications**
*   **Emergency & Resuscitation**: 
    *   Monitoring hourly urine output in critically ill patients, such as those with polytrauma, [[shock]], or [[acute kidney injury]].
*   **Therapeutic**:
    *   Relieving acute urinary retention.
    *   Providing bladder decompression during major operative procedures involving the urinary bladder, [[urethra]], or penis.
    *   Assisting bedridden patients who require short-term urinary assistance.
*   **Diagnostic**:
    *   Obtaining an uncontaminated urine specimen for urinalysis or urine culture in patients who cannot provide a clean catch (though suprapubic aspiration is preferred in infants).
    *   Performing a 24-hour urine collection for various laboratory investigations.
    *   Conducting urodynamic studies or administering contrast for a micturating cystourethrogram (MCU).

#### **Contraindications**
*   Known or suspected urethral injuries (e.g., pelvic fracture with blood at the urethral meatus).
*   Active infections of the distal urethra, glans penis, or prepuce (catheterization may introduce the infection proximally into the sterile [[bladder]]).
*   Post-operative state following hypospadias repair.

#### **Equipment Required**
*   **Foley catheter** of appropriate size (a silastic catheter is preferred if the tube has to stay for a prolonged period):
    *   **Newborns/Preterm babies**: 6–8 Fr (or a 6 CH feeding tube).
    *   **Children**: 8–10 Fr.
    *   **Older children/Adolescents**: 12 Fr.
*   Appropriate size sterile gloves and sterile drapes.
*   Cleaning agents (e.g., povidone-iodine solution or chlorhexidine).
*   Sterile lubricant (e.g., lidocaine gel or sterile K-Y jelly).
*   10 mL syringe pre-filled with sterile water (for balloon inflation).
*   Sterile container to receive the urine sample.
*   Urinary drainage bag.
*   Adhesive plaster or medical tape for securing the tube.

#### **Procedure**
> [!warning] Diagram Alert
> Anatomy of the male and female lower urinary tract demonstrating the path of the urethra into the urinary bladder

**General Preparation**
1. Obtain informed consent and explain the procedure to the child and parents to minimize anxiety. 
2. Wash hands, use a sterile towel, and wear sterile gloves employing a strict non-touch technique.
3. Test the catheter balloon by injecting 2–3 mL of sterile water to check for leaks, then deflate it completely.
4. Clean and drape the suprapubic area and genitalia.

**Method in Boys**
1. Estimate the length of the tube required by measuring from the tip of the penis to just above the symphysis pubis.
2. If the prepuce (foreskin) is intact, gently retract it to expose and clean the glans penis and the external urethral meatus.
3. Instill lidocaine gel or sterile lubricant directly into the urethra.
4. Grasp the penile shaft, extend it to straighten the urethra, and gently introduce the Foley catheter.
5. *Troubleshooting Resistance*: If resistance is felt at the external sphincter or [[prostate gland]], **do not force it**. Stop, allow the sphincter to relax, lower the penis towards the [[perineum]], and continue to advance. If it still fails, abandon the procedure and seek senior advice.
6. Advance the catheter its **entire length** into the bladder before inflating the balloon. *Clinical Pearl: Urine may start flowing while the catheter tip is still in the proximal urethra; prematurely inflating the balloon here can cause severe urethral perforation.*
7. Inject 5–10 mL of sterile water (as indicated on the catheter) to inflate the balloon, then gently pull back until resistance is felt at the bladder neck.
8. **Crucial Step**: Always reposition the foreskin over the glans to prevent [[Paediatric urology#Paraphimosis|paraphimosis]].

**Method in Girls**
1. Estimate the length required from the tip of the urethra to the symphysis pubis.
2. Have an assistant spread the labia majora.
3. Clean the labia majora, then carefully open the labia to clean the urethral meatus and labia minora.
4. Introduce the well-lubricated catheter its entire length to ensure it has entered the bladder before inflating the balloon, avoiding inadvertent inflation within the small [[vagina]].

**Post-Procedure**
*   Connect the long limb of the catheter to a urinary drainage bag.
*   Secure the catheter to the thigh or suprapubic area with adhesive plaster.
*   Document the procedure date, catheter size, volume of water used in the balloon, and the post-void residual urine volume.

#### **Complications**
*Easy Mnemonic to remember complications: **TRIBES***
*   **T**rauma (Injury to the urethra, urinary bladder, or external urethral meatus)
*   **R**etention / Blockage (Bypassing of urine around the catheter or clot/mucus blockage)
*   **I**nfection (urinary tract infection due to compromised asepsis)
*   **B**leeding ([[hematuria]])
*   **E**rroneous placement (Creation of a false passage, or inadvertent catheterization of the vagina)
*   **S**trictures & Swelling (Subsequent urethral stricture formation or paraphimosis due to failure to protract the foreskin).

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
