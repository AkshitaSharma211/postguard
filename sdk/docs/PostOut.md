# PostOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**title** | **str** |  | 
**content** | **str** |  | 
**status** | **str** |  | 
**flagged_reasons** | **List[str]** |  | 
**created_at** | **datetime** |  | 

## Example

```python
from moderation_sdk.models.post_out import PostOut

# TODO update the JSON string below
json = "{}"
# create an instance of PostOut from a JSON string
post_out_instance = PostOut.from_json(json)
# print the JSON string representation of the object
print(PostOut.to_json())

# convert the object into a dict
post_out_dict = post_out_instance.to_dict()
# create an instance of PostOut from a dict
post_out_from_dict = PostOut.from_dict(post_out_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


