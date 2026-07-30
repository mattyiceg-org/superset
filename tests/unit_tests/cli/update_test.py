# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
from click.testing import CliRunner
from flask_appbuilder import Model
from pytest_mock import MockerFixture

from superset.cli.update import sync_tags


def test_sync_tags_rebuilds_all_special_tags(
    mocker: MockerFixture, app_context: None
) -> None:
    """The command delegates to the three tag helpers with the metadata."""
    add_types = mocker.patch("superset.common.tags.add_types")
    add_owners = mocker.patch("superset.common.tags.add_owners")
    add_favorites = mocker.patch("superset.common.tags.add_favorites")

    result = CliRunner().invoke(sync_tags)

    assert result.exit_code == 0
    add_types.assert_called_once_with(Model.metadata)
    add_owners.assert_called_once_with(Model.metadata)
    add_favorites.assert_called_once_with(Model.metadata)
