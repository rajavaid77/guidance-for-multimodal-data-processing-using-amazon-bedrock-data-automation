# Instructions to create a Custom Blueprint for CMS 1500 Medical Claim Form in Amazon Bedrock Data Automation

In this guide, we will create a custom blueprint for processing CMS 1500 medical claim forms using Amazon Bedrock Data Automation (BDA). The CMS 1500 form is widely used for submitting medical claims to insurance providers in the United States.

## Step 1: Prepare Sample Document

To create a blueprint, you need to obtain a sample CMS 1500 filled form. You can find some samples in `assets/data/claims_review/cms_1500` folder of the repository.

## Step 2: Navigate to Bedrock Data Automation and Trigger Blueprint Generation

1. Navigate to the [AWS Management Console](https://console.aws.amazon.com/)
2. Search for "Bedrock" in the "Services" search bar and choose 'Amazon Bedrock' in the search results
3. In the Bedrock console, choose the "Custom output setup" menu under Data Automation
   ![Bedrock console navigation pane with Data Automation, Custom output setup highlighted][screenshot_nav_to_custom_output_setup]

4. In the Custom output setup screen, choose "Create Blueprint"
   ![Custom output setup page with the Create blueprint button highlighted][screenshot_nav_to_create_blueprint]

5. In the Create blueprint screen, select upload from computer, then `Choose file`.
   ![Create blueprint page with Upload from Computer selected and a Choose file button][screenshot_create_blueprint_view]

6. Browse to the sample CMS 1500 form at `assets/data/claims_review/cms_1500/sample1_cms-1500-P.pdf` in your clone of the repo in your local computer, then select the file and choose open.

7. Verify the document preview and choose `Upload`. If you see a `Create bucket confirmation` then choose `Confirm` to confirm creation of bucket.  BDA creates an Amazon S3 bucket in your AWS Account. This would be used to store user assets
   ![Document preview of sample1_cms-1500-P.pdf with the file selected and Upload File button][screenshot_upload_blueprint_view]

8. Once the sample is uploaded, the Generate Blueprint button is enabled. You can optionally provide a prompt to create a blueprint.  If you do not provide a prompt the Blueprint prompt AI will instead generate one.
   ![Blueprint prompt box holding the CMS-1500 field name list, Generate blueprint button highlighted][screenshot_blueprint_prompt]

9. Choose `Generate Blueprint` to start the BDA blueprint creation process. BDA will analyze the sample document to find any matching blueprint from sample blueprints global catalog 
   ![Blueprint prompt panel while generating, Regenerate blueprint disabled and Extractions empty][screenshot_generate_blueprint]

10. When BDA has no matches from global catalog, BDA presents a `Create a blueprint` pop-up. In the pop-up box, under `Blueprint name`, Enter `claims-review-cms-1500` and choose `Create Blueprint` to start the BDA job to extract keys, values from the sample document to create a blueprint.
   ![Create a blueprint dialog with the blueprint name claims-review-cms-1500 entered][screenshot_name_blueprint]

> [!Important]
>By default the claims review stack uses the blueprint name `claims-review-cms-1500`. To use another name you would need to add a `blueprint_name:<<your_chosen_blueprint_name` to the --context parameter when running the `cdk deploy` command for the stack. See [Customize Stack Parameters](b_claims_review_01_deploy.md#customize_stack_parameters)


## Step 3: Review and Refine the Blueprint

1. Once BDA has extracted the fields and values, you can view them in Blueprint `Extractions` section. You might see various sections including:
   - Patient and Insured Information
   - Physician or Supplier Information
   - Diagnosis Codes
   - Service Lines (potentially multiple)
> [!Note]
>Your `Extractions` output may vary depending on if you entered a `Blueprint prompt` or based on the `AI Generated prompt for the current blueprint` 


   ![Blueprint panel with 42 extractions such as amount_paid, balance_due and diagnosis_1, with results and confidence][screenshot_extracted_fields]

2. Choose `Save and exit blueprint prompt` to save the blueprint along with the `Extractions` schema
![Create blueprint page after generation, Save and exit blueprint prompt button highlighted][screenshot_save_blueprint]


## Step 4: Refine and Iterate
1. Once the blueprint is created, you can manually refine the Blueprint in the `Blueprint` section of the page.
2. You can add / update the extracted fields.
3. Choose `Save blueprint` and `Save changes` to the blueprint
![claims-review-cms-1500 blueprint page with the Save blueprint menu open showing Save changes][screenshot_save_changes_to_blueprint]

4. You can also return to the blueprint at a later time to view and make adjustments.
 - From the Amazon Bedrock console, Choose `Custom output setup`-> `Custom Blueprints` to view a list of blueprints created by you. 
 - Choose the blueprint name to view blueprint details. 
 ![Custom blueprints tab listing the claims-review-cms-1500 document blueprint][screenshot_blueprint_view]
 - `Upload` a sample document and `Generate result` to see `Extraction` result
 ![CMS-1500 sample file selected with Generate result button, next to extraction fields showing No results][screenshot_generate_results]
 - Continue editing the blueprint and `Save blueprint` when done editing

5. Choose `Download` to download the results to your local computer and review the extracted values along with confidence and explainability info
6. Repeat the testing process with various CMS 1500 forms to ensure consistency and accuracy
7. Finally, you can save the blueprint


By following these steps, you'll have created a custom blueprint in Amazon Bedrock Data Automation specifically designed to extract key information from CMS 1500 medical claim forms. This blueprint can be used to process large volumes of claims efficiently, supporting tasks such as claims processing, auditing, and data analysis in healthcare administration.

[screenshot_nav_to_custom_output_setup]: ../../assets/screenshots/claims_review_docs/navigate-to-bda.jpg
[screenshot_nav_to_create_blueprint]: ../../assets/screenshots/claims_review_docs/create-blueprint.jpg
[screenshot_create_blueprint_view]: ../../assets/screenshots/claims_review_docs/create-blueprint-view.jpg
[screenshot_upload_blueprint_view]: ../../assets/screenshots/claims_review_docs/upload-blueprint-sample.jpg
[screenshot_blueprint_prompt]: ../../assets/screenshots/claims_review_docs/blueprint-prompt.jpg
[screenshot_generate_blueprint]: ../../assets/screenshots/claims_review_docs/generate-blueprint.jpg
[screenshot_name_blueprint]: ../../assets/screenshots/claims_review_docs/name-blueprint.jpg
[screenshot_extracted_fields]: ../../assets/screenshots/claims_review_docs/extracted_fields.jpg
[screenshot_save_blueprint]: ../../assets/screenshots/claims_review_docs/save_blueprint.jpg
[screenshot_save_changes_to_blueprint]: ../../assets/screenshots/claims_review_docs/save_changes_to_blueprint.jpg
[screenshot_generate_results]: ../../assets/screenshots/claims_review_docs/generate_results.jpg
[screenshot_blueprint_view]: ../../assets/screenshots/claims_review_docs/blueprint_view.jpg